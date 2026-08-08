import unittest
from app.core.access_control import AccessControl

class TestAccessControl(unittest.TestCase):
    def setUp(self):
        self.ac = AccessControl()
        self.ac.admins = {"123456789"}
        self.ac.whitelist = {"987654321"}

    def test_admin_recognition(self):
        self.assertTrue(self.ac.is_admin("123456789@s.whatsapp.net"))
        self.assertFalse(self.ac.is_admin("555555555@s.whatsapp.net"))

    def test_public_mode_access(self):
        self.ac.mode = "public"
        self.assertTrue(self.ac.is_allowed("555555555@s.whatsapp.net"))
        self.assertTrue(self.ac.is_allowed("123456789@s.whatsapp.net"))

    def test_whitelist_mode_access(self):
        self.ac.mode = "whitelist"
        # Admin is allowed
        self.assertTrue(self.ac.is_allowed("123456789@s.whatsapp.net"))
        # Whitelisted user is allowed
        self.assertTrue(self.ac.is_allowed("987654321@s.whatsapp.net"))
        # Random user is denied
        self.assertFalse(self.ac.is_allowed("555555555@s.whatsapp.net"))

    def test_whitelist_dynamic_modification(self):
        self.ac.mode = "whitelist"
        new_user = "111222333@s.whatsapp.net"

        self.assertFalse(self.ac.is_allowed(new_user))

        # Add to whitelist
        self.ac.add_to_whitelist(new_user)
        self.assertTrue(self.ac.is_allowed(new_user))

        # Remove from whitelist
        self.ac.remove_from_whitelist(new_user)
        self.assertFalse(self.ac.is_allowed(new_user))

if __name__ == "__main__":
    unittest.main()
