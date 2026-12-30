import json
import os
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from billing.models import ensure_default_packages
from exams.models import Exam

User = get_user_model()


class MCPServerTests(TestCase):
    def setUp(self):
        ensure_default_packages()
        self.user = User.objects.create_user(
            username='mcp_student',
            password='StrongPass123!',
            email='mcp@example.com',
            full_name='MCP Student',
            coins=250,
        )
        self.exam = Exam.objects.create(
            id='cefr-reading-mcp',
            slug='cefr-reading-mcp',
            title='CEFR Reading MCP Test',
            exam_family=Exam.ExamFamily.CEFR,
            coin_price=20,
            is_active=True,
        )
        self.rpc_url = reverse('mcp_server:rpc')
        self.api_key = 'super-secret-mcp-key'

    def _rpc(self, method: str, params=None, req_id=1, api_key=None):
        headers = {}
        key = self.api_key if api_key is None else api_key
        if key:
            headers['HTTP_AUTHORIZATION'] = f'Bearer {key}'
        payload = {'jsonrpc': '2.0', 'method': method}
        if req_id is not None:
            payload['id'] = req_id
        if params is not None:
            payload['params'] = params
        return self.client.post(
            self.rpc_url,
            data=json.dumps(payload),
            content_type='application/json',
            **headers,
        )

    def test_auth_required_when_api_key_set(self):
        with patch.dict(os.environ, {'MCP_API_KEY': self.api_key}):
            unauth = self._rpc('ping', api_key='')
            self.assertEqual(unauth.status_code, 401)

            wrong = self._rpc('ping', api_key='wrong-key')
            self.assertEqual(wrong.status_code, 401)

            ok = self._rpc('ping')
            self.assertEqual(ok.status_code, 200)
            self.assertEqual(ok.json()['result'], {})

    def test_initialize_tools_and_resources(self):
        with patch.dict(os.environ, {'MCP_API_KEY': self.api_key}):
            init = self._rpc('initialize', {'protocolVersion': '2025-03-26'})
            self.assertEqual(init.status_code, 200)
            self.assertEqual(init.json()['result']['serverInfo']['name'], 'learnnow-mcp')

            tools_resp = self._rpc('tools/list')
            tool_names = [t['name'] for t in tools_resp.json()['result']['tools']]
            self.assertIn('list_exams', tool_names)
            self.assertIn('get_user_stats', tool_names)
            self.assertIn('list_coin_packages', tool_names)

            # Call list_exams
            call_ex = self._rpc('tools/call', {'name': 'list_exams', 'arguments': {'family': 'cefr'}})
            ex_data = json.loads(call_ex.json()['result']['content'][0]['text'])
            self.assertEqual(ex_data['count'], 1)
            self.assertEqual(ex_data['exams'][0]['slug'], 'cefr-reading-mcp')

            # Call get_user_stats
            call_u = self._rpc('tools/call', {'name': 'get_user_stats', 'arguments': {'identifier': 'mcp_student'}})
            u_data = json.loads(call_u.json()['result']['content'][0]['text'])
            self.assertEqual(u_data['user']['coins'], 250)

            # Resources list & read
            res_list = self._rpc('resources/list')
            uris = [r['uri'] for r in res_list.json()['result']['resources']]
            self.assertIn('learnnow://billing/packages', uris)

            res_read = self._rpc('resources/read', {'uri': 'learnnow://billing/packages'})
            pkg_data = json.loads(res_read.json()['result']['contents'][0]['text'])
            self.assertEqual(len(pkg_data['packages']), 3)

    def test_admin_only_blocks_public_info_and_allows_exam_upload(self):
        # MCP_API_KEY bo'sh bo'lsa ham oddiy foydalanuvchiga yopiq (fail-closed)
        with patch.dict(os.environ, {'MCP_API_KEY': ''}):
            info_denied = self.client.get(reverse('mcp_server:info'))
            self.assertEqual(info_denied.status_code, 401)

        with patch.dict(os.environ, {'MCP_API_KEY': self.api_key}):
            # Admin AI agent orqali yangi test + bo'lim + savol yuklaydi
            create_resp = self._rpc('tools/call', {
                'name': 'create_exam',
                'arguments': {
                    'slug': 'cefr-reading-ai-new',
                    'title': 'CEFR Reading — AI Uploaded',
                    'exam_family': 'cefr',
                    'skill': 'reading',
                    'duration_minutes': 60,
                    'sections': [
                        {
                            'order_no': 1,
                            'skill': 'reading',
                            'title': 'Part 1: Short Text',
                            'config_json': {'passage': 'Sample reading passage text.'},
                            'questions': [
                                {
                                    'order_no': 1,
                                    'q_type': 'mcq',
                                    'prompt': 'What is the main topic?',
                                    'payload_json': {'options': ['A', 'B', 'C', 'D'], 'answer': 'A'},
                                    'points': 1,
                                }
                            ],
                        }
                    ],
                },
            })
            self.assertEqual(create_resp.status_code, 200)
            result = json.loads(create_resp.json()['result']['content'][0]['text'])
            self.assertTrue(result['created'])
            self.assertEqual(result['coin_price'], 20)
            self.assertEqual(result['sections_saved'], 1)
            self.assertEqual(result['questions_saved'], 1)
            self.assertTrue(Exam.objects.filter(slug='cefr-reading-ai-new').exists())

    def test_mcp_articles_create_with_image_and_update(self):
        tiny_png_b64 = 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII='
        with patch.dict(os.environ, {'MCP_API_KEY': self.api_key}):
            r_create = self._rpc('tools/call', {
                'name': 'create_article',
                'arguments': {
                    'title': 'MCP AI Generated Article',
                    'subtitle': 'About language learning',
                    'language': 'english',
                    'topic': 'technology',
                    'kind': 'article',
                    'level_code': 'B2',
                    'body': 'First paragraph.\n\nSecond paragraph.',
                    'cover_image_base64': tiny_png_b64,
                },
            })
            self.assertEqual(r_create.status_code, 200)
            c_data = json.loads(r_create.json()['result']['content'][0]['text'])
            self.assertTrue(c_data['created'])
            self.assertEqual(c_data['coin_price'], 20)
            self.assertFalse(c_data['is_active'])
            self.assertIn('/media/articles/covers/', c_data['cover_image_url'])

            r_list = self._rpc('tools/call', {
                'name': 'list_articles',
                'arguments': {'language': 'english'},
            })
            l_data = json.loads(r_list.json()['result']['content'][0]['text'])
            self.assertEqual(l_data['count'], 1)
            self.assertEqual(l_data['articles'][0]['slug'], c_data['slug'])

            r_upd = self._rpc('tools/call', {
                'name': 'update_article',
                'arguments': {
                    'slug': c_data['slug'],
                    'cover_image_url': 'https://images.unsplash.com/photo-1677442136019-21780ecad995',
                    'is_active': True,
                },
            })
            u_data = json.loads(r_upd.json()['result']['content'][0]['text'])
            self.assertTrue(u_data['updated'])
            self.assertTrue(u_data['is_active'])
            self.assertIn('unsplash.com', u_data['cover_image_url'])

    def test_teacher_vs_super_admin_mcp_role_isolation_and_audit(self):
        from .models import MCPApiToken, MCPAuditLog

        teacher = User.objects.create_user(
            username='ustoz_ali',
            password='StrongPass123!',
            email='ali@example.com',
            full_name='Ali Ustoz',
            role=User.Role.TEACHER,
        )
        superadmin = User.objects.create_superuser(
            username='boss_admin',
            password='StrongPass123!',
            email='boss@example.com',
            full_name='Boss Admin',
        )
        _, teacher_key = MCPApiToken.create_for_user(teacher, 'Ali Claude', MCPApiToken.RoleScope.TEACHER)
        _, admin_key = MCPApiToken.create_for_user(superadmin, 'Boss Claude', MCPApiToken.RoleScope.SUPER_ADMIN)

        # 1. Ustoz tokeni: whoami va tools/list da moliya toollari ko'rinmaydi!
        r_who = self._rpc('tools/call', {'name': 'whoami', 'arguments': {}}, api_key=teacher_key)
        who_data = json.loads(r_who.json()['result']['content'][0]['text'])
        self.assertEqual(who_data['role_scope'], 'teacher')
        self.assertEqual(who_data['user']['username'], 'ustoz_ali')
        self.assertNotIn('get_platform_summary', who_data['allowed_tools'])
        self.assertNotIn('list_recent_orders', who_data['allowed_tools'])
        self.assertIn('create_exam', who_data['allowed_tools'])

        # 2. Ustoz moliya toolini to'g'ridan-to'g'ri chaqirsa -> 403 va AuditLog(denied)
        r_denied = self._rpc('tools/call', {'name': 'get_platform_summary', 'arguments': {}}, api_key=teacher_key)
        self.assertEqual(r_denied.status_code, 403)
        self.assertTrue(MCPAuditLog.objects.filter(user=teacher, tool_name='get_platform_summary', status='denied').exists())

        # 3. Ustoz test yaratsa -> created_by=teacher va is_active majburiy False!
        r_ex = self._rpc('tools/call', {
            'name': 'create_exam',
            'arguments': {
                'slug': 'teacher-own-reading',
                'title': 'Ali Ustoz Reading',
                'exam_family': 'ielts',
                'skill': 'reading',
                'is_active': True,  # Ustoz True yuborsa ham False bo'lib qoladi
                'coin_price': 999,  # Narx ham o'zgarmaydi (20 qoladi)
                'sections': [{
                    'order_no': 1, 'skill': 'reading', 'title': 'Part 1',
                    'config_json': {'passage': {'paragraphs': ['Vertical farms use less water.']}},
                    'questions': [{'order_no': 1, 'q_type': 'mcq', 'prompt': 'Q1', 'payload_json': {'options': ['A', 'B'], 'correct_index': 0}}],
                }],
            },
        }, api_key=teacher_key)
        self.assertEqual(r_ex.status_code, 200)
        created_ex = Exam.objects.get(slug='teacher-own-reading')
        self.assertEqual(created_ex.created_by_id, teacher.id)
        self.assertFalse(created_ex.is_active)
        self.assertEqual(created_ex.coin_price, 20)

        # 4. Ustoz o'z savoliga evidence qo'sha oladi va QA yurgiza oladi, lekin boshqa testga tegolmaydi!
        r_uq = self._rpc('tools/call', {
            'name': 'update_question',
            'arguments': {'exam_slug': 'teacher-own-reading', 'section_order_no': 1, 'question_order_no': 1, 'evidence': 'Vertical farms use less water.'},
        }, api_key=teacher_key)
        self.assertTrue(json.loads(r_uq.json()['result']['content'][0]['text'])['updated'])

        r_qa = self._rpc('tools/call', {'name': 'run_exam_qa', 'arguments': {'exam_slug': 'teacher-own-reading'}}, api_key=teacher_key)
        self.assertTrue(json.loads(r_qa.json()['result']['content'][0]['text'])['is_ready'])

        r_other = self._rpc('tools/call', {
            'name': 'add_exam_section',
            'arguments': {'exam_slug': 'cefr-reading-mcp', 'order_no': 9, 'skill': 'reading', 'title': 'Hack'},
        }, api_key=teacher_key)
        self.assertIn('Ruxsat rad etildi', r_other.json()['result']['content'][0]['text'])

        # 5. Super Admin tokeni moliya tooliga bemalol kira oladi!
        r_boss = self._rpc('tools/call', {'name': 'get_platform_summary', 'arguments': {}}, api_key=admin_key)
        self.assertEqual(r_boss.status_code, 200)
        self.assertIn('total_revenue_uzs', json.loads(r_boss.json()['result']['content'][0]['text']))
        self.assertTrue(MCPAuditLog.objects.filter(user=superadmin, tool_name='get_platform_summary', status='ok').exists())

        # 6. 7 ta Super Admin Executive toollari:
        # 6a. get_revenue_report
        r_rev = self._rpc('tools/call', {'name': 'get_revenue_report', 'arguments': {'days': 7}}, api_key=admin_key)
        self.assertIn('period_revenue_uzs', json.loads(r_rev.json()['result']['content'][0]['text']))

        # 6b. get_teachers_report
        r_tr = self._rpc('tools/call', {'name': 'get_teachers_report', 'arguments': {}}, api_key=admin_key)
        tr_data = json.loads(r_tr.json()['result']['content'][0]['text'])
        self.assertTrue(any(a['username'] == 'ustoz_ali' for a in tr_data['authors']))

        # 6c. adjust_user_coins (+150 tanga)
        r_coin = self._rpc('tools/call', {
            'name': 'adjust_user_coins',
            'arguments': {'identifier': 'mcp_student', 'amount': 150, 'reason': 'Tanlov bonusi'},
        }, api_key=admin_key)
        c_res = json.loads(r_coin.json()['result']['content'][0]['text'])
        self.assertEqual(c_res['balance_after'], 400)

        # 6d. update_coin_package
        r_pkg = self._rpc('tools/call', {
            'name': 'update_coin_package',
            'arguments': {'code': 'starter', 'coins': 1250},
        }, api_key=admin_key)
        self.assertEqual(json.loads(r_pkg.json()['result']['content'][0]['text'])['coins'], 1250)

        # 6e. set_user_role_or_status
        r_role = self._rpc('tools/call', {
            'name': 'set_user_role_or_status',
            'arguments': {'identifier': 'mcp_student', 'role': 'teacher'},
        }, api_key=admin_key)
        self.assertEqual(json.loads(r_role.json()['result']['content'][0]['text'])['role'], 'teacher')

        # 6f. approve_exam (QA o'tgan teacher-own-reading ni ochish)
        r_app = self._rpc('tools/call', {
            'name': 'approve_exam',
            'arguments': {'exam_slug': 'teacher-own-reading'},
        }, api_key=admin_key)
        self.assertTrue(json.loads(r_app.json()['result']['content'][0]['text'])['approved'])
        created_ex.refresh_from_db()
        self.assertTrue(created_ex.is_active)

        # 6g. get_mcp_audit_logs
        r_aud = self._rpc('tools/call', {'name': 'get_mcp_audit_logs', 'arguments': {'limit': 10}}, api_key=admin_key)
        self.assertGreater(json.loads(r_aud.json()['result']['content'][0]['text'])['count'], 0)

        # Ustoz bu 7 ta toolning birortasiga ham kira olmaydi (403)
        for restricted in ('get_revenue_report', 'get_teachers_report', 'adjust_user_coins', 'update_coin_package', 'set_user_role_or_status', 'get_mcp_audit_logs', 'approve_exam'):
            resp_deny = self._rpc('tools/call', {'name': restricted, 'arguments': {}}, api_key=teacher_key)
            self.assertEqual(resp_deny.status_code, 403)
