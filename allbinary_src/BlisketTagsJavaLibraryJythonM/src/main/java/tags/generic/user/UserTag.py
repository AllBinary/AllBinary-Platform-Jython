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
# package tags.generic.user

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.tags.StoreValidationTransformTag import StoreValidationTransformTag


@java_inherited_overloads
class UserTag(StoreValidationTransformTag):
    def _java_defaults(self):
        vars(self).setdefault("role", None)

    def _init_fields(self):
        if "role" not in vars(self): self.role = None
    

    def __init__(self):
        UserTag._java_defaults(self)
        super(UserTag, self).__init__()
        UserTag._init_fields(self)
    

    @java_hints(value="str")
    def setRole(self, value):
        from ab.org.allbinary.business.user.role.UserRoleData import UserRoleData
        self.role = value
        self.getPropertiesHashMap().put(UserRoleData.NAME, self.role)
    

    # throws JspTagException
    def doStartTag(self):
        from ab.org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        try:
            if self.getCommand() is not None:
                if java_compare_to(self.getCommand(), (GLOBALS2.EDIT if GLOBALS2.EDIT is not None else "null") + (GLOBALS2.EDIT if GLOBALS2.EDIT is not None else "null")) == 0:
                    self.setName("Edit Session Validation User View - i.e. User Profile Edit")
                    self.setObjectFile("views.generic.user.EditValidationView")
                if java_compare_to(self.getCommand(), GLOBALS2.NEW) == 0:
                    self.setName("New User View")
                    self.setObjectFile("views.generic.user.NewUserView")
                elif java_compare_to(self.getCommand(), self.commonStrings.INSERT) == 0:
                    self.setName("Add Validation User View")
                    self.setObjectFile("views.generic.user.AddValidationUserView")
                elif java_compare_to(self.getCommand(), GLOBALS2.VIEW) == 0:
                    self.setName("Validation User View")
                    self.setObjectFile("views.generic.user.ViewValidationUserView")
                elif java_compare_to(self.getCommand(), GLOBALS2.EDIT) == 0:
                    self.setName("Validation User View")
                    self.setObjectFile("views.generic.user.EditValidationUserView")
                elif java_compare_to(self.getCommand(), self.commonStrings.UPDATE) == 0:
                    self.setName("Update Validation User View")
                    self.setObjectFile("views.generic.user.UpdateValidationUserView")
                elif java_compare_to(self.getCommand(), self.commonStrings.DELETE) == 0:
                    self.setName("Delete Validation User View")
                    self.setObjectFile("views.generic.user.DeleteValidationUserView")
                elif java_compare_to(self.getCommand(), GLOBALS2.BACKUP) == 0:
                    raise Exception("View not implemented")
                elif java_compare_to(self.getCommand(), GLOBALS2.RESTORE) == 0:
                    raise Exception("View not implemented")
                elif java_compare_to(self.getCommand(), self.commonStrings.DROP) == 0:
                    raise Exception("View not implemented")
                elif java_compare_to(self.getCommand(), self.commonStrings.CREATE) == 0:
                    raise Exception("View not implemented")
                else:
                    raise Exception("No Such View Command: " + (_js if [_js for _js in (self.getCommand(),)][0] is not None else "null"))
                return java_super_call(super(UserTag, self), "doStartTag")
            raise Exception("Command Null")
        except Exception as e:
            AbResponseHandler.sendJspTagRedirect(self.pageContext, e)
            return self.SKIP_BODY
# from javax.servlet.jsp.JspTagException import JspTagException
# from org.allbinary.business.user.role.UserRoleData import UserRoleData
# from org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
# from org.allbinary.globals.GLOBALS2 import GLOBALS2


