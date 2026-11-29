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
# package org.allbinary.business.user.modules.admin.store.web.workflow.editor

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.business.user.modules.User import User


@java_inherited_overloads
class WorkflowEditorWebStoreAdminUser(User):

    def __init__(self, *args):
        if len(args) == 0:
            WorkflowEditorWebStoreAdminUser._constructor0(self, *args)
        elif len(args) == 1:
            WorkflowEditorWebStoreAdminUser._constructor1(self, *args)
    

    def _constructor0(self):
        super(WorkflowEditorWebStoreAdminUser, self).__init__()
    

    def _constructor1(self, userHashMap):
        from ab.java.util.HashMap import HashMap
        super(WorkflowEditorWebStoreAdminUser, self).__init__(userHashMap)
    

    def validateSession(self, weblisketSession):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface
        java_super_call(super(WorkflowEditorWebStoreAdminUser, self), "validateSession", weblisketSession)
        self.updateSession(weblisketSession)
    

    def updateSession(self, weblisketSession):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface
        weblisketSession.setStoreName(self.getPermissions())
# from java.util.HashMap import HashMap
# from org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface


