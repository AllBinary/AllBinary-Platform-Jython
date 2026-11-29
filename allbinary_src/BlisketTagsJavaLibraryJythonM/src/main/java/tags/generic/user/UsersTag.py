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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.tags.StoreValidationTransformTag import StoreValidationTransformTag


@java_inherited_overloads
class UsersTag(StoreValidationTransformTag):
    def _java_defaults(self):
        vars(self).setdefault("role", None)

    def _init_fields(self):
        if "role" not in vars(self): self.role = None
    

    def __init__(self):
        UsersTag._java_defaults(self)
        super(UsersTag, self).__init__()
        UsersTag._init_fields(self)
    

    def setRole(self, value):
        self.role = value
    

    # throws JspTagException
    def doStartTag(self):
        from ab.org.allbinary.business.user.role.UserRoleData import UserRoleData
        from ab.org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        try:
            self.setName("Generic Users View")
            self.setObjectFile("views.generic.user.UsersValidationView")
            if self.getCommand() is not None:
                self.getPropertiesHashMap().put(UserRoleData.NAME, self.role)
                if self.getCommand().compareTo(GLOBALS2.VIEW) == 0:
                    pass
                else:
                    raise Exception("No Such View Command: " + unicode(self.getCommand()))
                return java_super_call(super(UsersTag, self), "doStartTag")
            raise Exception("Command Null")
        except Exception as e:
            AbResponseHandler.sendJspTagRedirect(self.pageContext, e)
            return self.SKIP_BODY
# from javax.servlet.jsp.JspTagException import JspTagException
# from org.allbinary.business.user.role.UserRoleData import UserRoleData
# from org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
# from org.allbinary.globals.GLOBALS2 import GLOBALS2


