from typing import Set
from app.config import settings
from app.utils.helpers import clean_phone_number

class AccessControl:
    """
    Manages Whitelist & Admin permissions for bot interactions.
    """
    def __init__(self):
        self.mode = settings.ACCESS_MODE  # "public" or "whitelist"
        self.admins: Set[str] = {clean_phone_number(num) for num in settings.get_admin_list()}
        self.whitelist: Set[str] = {clean_phone_number(num) for num in settings.get_whitelist_set()}

    def is_admin(self, jid: str) -> bool:
        clean_num = clean_phone_number(jid)
        return clean_num in self.admins or jid in settings.get_admin_list()

    def is_allowed(self, jid: str) -> bool:
        if self.is_admin(jid):
            return True

        if self.mode == "public":
            return True

        clean_num = clean_phone_number(jid)
        return clean_num in self.whitelist

    def add_to_whitelist(self, jid: str) -> bool:
        clean_num = clean_phone_number(jid)
        self.whitelist.add(clean_num)
        return True

    def remove_from_whitelist(self, jid: str) -> bool:
        clean_num = clean_phone_number(jid)
        if clean_num in self.whitelist:
            self.whitelist.remove(clean_num)
            return True
        return False

    def set_mode(self, mode: str):
        if mode in ["public", "whitelist"]:
            self.mode = mode

access_control = AccessControl()
