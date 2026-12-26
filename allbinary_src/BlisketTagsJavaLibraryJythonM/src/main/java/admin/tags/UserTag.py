# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package admin.tags

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.admin.tags.TableTag import TableTag


@java_inherited_overloads
class UserTag(TableTag):
    def _java_defaults(self):
        vars(self).setdefault("role", None)
        vars(self).setdefault("enable", None)

    def _init_fields(self):
        if "role" not in vars(self): self.role = None
        if "enable" not in vars(self): self.enable = None
    

    def __init__(self):
        UserTag._java_defaults(self)
        from ab.admin.taghelpers.UserHelperFactory import UserHelperFactory
        super(UserTag, self).__init__()
        UserTag._init_fields(self)
        self.setTagHelperFactory(UserHelperFactory())
        self.setTagRequestHelperFactory(UserHelperFactory())
    

    @java_hints(value="str")
    def setRole(self, value):
        from ab.org.allbinary.business.user.role.UserRoleData import UserRoleData
        self.role = value
        self.getPropertiesHashMap().put(UserRoleData.NAME, self.role)
    

    @java_hints(value="str")
    def setEnable(self, value):
        from ab.org.allbinary.business.entry.EntryData import EntryData
        self.enable = value
        self.getPropertiesHashMap().put(EntryData.getInstance().ENABLE, self.enable)
    

    # throws JspTagException
    def doStartTag(self):
        from ab.org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
        try:
            if java_predicate(self, "isEnabled"):
                return java_super_call(super(UserTag, self), "doStartTag")
            return self.SKIP_BODY
        except Exception as e:
            AbResponseHandler.sendJspTagRedirect(self.pageContext, e)
            return self.SKIP_BODY
# from javax.servlet.jsp.JspTagException import JspTagException
# from admin.taghelpers.UserHelperFactory import UserHelperFactory
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.user.role.UserRoleData import UserRoleData
# from org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler


