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
# package tags.admin

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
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
    

    def setRole(self, value):
        from ab.org.allbinary.business.user.role.UserRoleData import UserRoleData
        self.role = value
        self.getPropertiesHashMap().put(UserRoleData.NAME, self.role)
    

    # throws JspTagException
    def doStartTag(self):
        from ab.org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
        from ab.org.allbinary.logic.communication.sql.SqlStrings import SqlStrings
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        try:
            if self.getCommand() is not None:
                if self.getCommand().compareTo(GLOBALS2.NEW) == 0:
                    self.setName("New User View")
                    self.setObjectFile("views.admin.user.NewUserView")
                elif self.getCommand().compareTo(self.commonStrings.INSERT) == 0 or self.getCommand().compareTo(SqlStrings.getInstance().INSERT_INTO) == 0:
                    self.setName("Add Validation User View")
                    self.setObjectFile("views.admin.user.AddValidationUserView")
                elif self.getCommand().compareTo(GLOBALS2.VIEW) == 0:
                    self.setName("Validation User View")
                    self.setObjectFile("views.admin.user.ViewValidationUserView")
                elif self.getCommand().compareTo(GLOBALS2.EDIT) == 0:
                    self.setName("Validation User View")
                    self.setObjectFile("views.admin.user.EditValidationUserView")
                elif self.getCommand().compareTo(self.commonStrings.UPDATE) == 0 or self.getCommand().compareTo(SqlStrings.getInstance().UPDATE) == 0:
                    self.setName("Update Validation User View")
                    self.setObjectFile("views.admin.user.UpdateValidationUserView")
                elif self.getCommand().compareTo(self.commonStrings.DELETE) == 0:
                    self.setName("Delete Validation User View")
                    self.setObjectFile("views.admin.user.DeleteValidationUserView")
                elif self.getCommand().compareTo(GLOBALS2.BACKUP) == 0:
                    raise Exception("View not implemented")
                elif self.getCommand().compareTo(GLOBALS2.RESTORE) == 0:
                    raise Exception("View not implemented")
                elif self.getCommand().compareTo(self.commonStrings.DROP) == 0:
                    raise Exception("View not implemented")
                elif self.getCommand().compareTo(self.commonStrings.CREATE) == 0:
                    raise Exception("View not implemented")
                else:
                    raise Exception("No Such View Command: " + unicode(self.getCommand()))
                return java_super_call(super(UserTag, self), "doStartTag")
            raise Exception("Command Null")
        except Exception as e:
            AbResponseHandler.sendJspTagRedirect(self.pageContext, e)
            return self.SKIP_BODY
# from javax.servlet.jsp.JspTagException import JspTagException
# from org.allbinary.business.user.role.UserRoleData import UserRoleData
# from org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
# from org.allbinary.logic.communication.sql.SqlStrings import SqlStrings
# from org.allbinary.globals.GLOBALS2 import GLOBALS2


