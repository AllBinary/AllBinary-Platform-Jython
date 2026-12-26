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
# package admin.taghelpers

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.admin.taghelpers.TagHelper import TagHelper


@java_inherited_overloads
class BasicTextEmailHelper(TagHelper):
    def _java_defaults(self):
        vars(self).setdefault("abeClientInformation", None)
        vars(self).setdefault("hashMap", None)
        vars(self).setdefault("pageContext", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.system.security.licensing.ServiceClientInformationInterfaceFactory import ServiceClientInformationInterfaceFactory
        self.abeClientInformation = ServiceClientInformationInterfaceFactory.getInstance()
        if "hashMap" not in vars(self): self.hashMap = None
        if "pageContext" not in vars(self): self.pageContext = None
    

    @java_hints(hashMap="HashMap", pageContext="PageContext")
    def __init__(self, hashMap, pageContext):
        BasicTextEmailHelper._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        super(BasicTextEmailHelper, self).__init__()
        BasicTextEmailHelper._init_fields(self)
        self.pageContext = pageContext
        self.hashMap = hashMap
    

    # throws Exception
    def send(self):
        from ab.org.allbinary.logic.communication.smtp.event.UserEmailEventNameData import UserEmailEventNameData
        from ab.org.allbinary.logic.communication.smtp.event.handler.UserEmailEventHandler import UserEmailEventHandler
        from ab.org.allbinary.logic.communication.smtp.event.handler.factory.AdminUserEmailEventHandlerSingletons import AdminUserEmailEventHandlerSingletons
        from ab.org.allbinary.logic.communication.smtp.info.AdminEmailInfo import AdminEmailInfo
        from ab.org.allbinary.logic.communication.smtp.info.BasicEmailInfo import BasicEmailInfo
        from ab.org.allbinary.logic.communication.smtp.info.EmailInfo import EmailInfo
        adminEmailSubject = self.hashMap.get("Subject")
        adminEmailTextBody = self.hashMap.get("Body")
        adminBasicEmailInfo = AdminEmailInfo(adminEmailSubject, adminEmailTextBody)
        adminEmailInfo = EmailInfo(adminBasicEmailInfo)
        adminUserEmailEventHandler = AdminUserEmailEventHandlerSingletons.getInstance().getInstance(self.abeClientInformation, UserEmailEventNameData.INSTALLER)
        adminUserEmailEventHandler.receiveEmailInfo(UserEmailEventNameData.INSTALLER, adminEmailInfo)
# from java.util.HashMap import HashMap
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.logic.communication.smtp.event.UserEmailEventNameData import UserEmailEventNameData
# from org.allbinary.logic.communication.smtp.event.handler.UserEmailEventHandler import UserEmailEventHandler
# from org.allbinary.logic.communication.smtp.event.handler.factory.AdminUserEmailEventHandlerSingletons import AdminUserEmailEventHandlerSingletons
# from org.allbinary.logic.communication.smtp.info.AdminEmailInfo import AdminEmailInfo
# from org.allbinary.logic.communication.smtp.info.BasicEmailInfo import BasicEmailInfo
# from org.allbinary.logic.communication.smtp.info.EmailInfo import EmailInfo
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.ServiceClientInformationInterfaceFactory import ServiceClientInformationInterfaceFactory


