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
# package org.allbinary.input.automation.osgi

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.osgi.framework.ServiceFactory import ServiceFactory


class InputAutomationServiceFactory(ServiceFactory):
    inputAutomationServiceFactory = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
    

    def __init__(self):
        InputAutomationServiceFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return InputAutomationServiceFactory.inputAutomationServiceFactory
    

    @java_hints(bundle="Bundle", registration="ServiceRegistration")
    def getService(self, bundle, registration):
        from ab.org.osgi.framework.Bundle import Bundle
        from ab.org.osgi.framework.ServiceRegistration import ServiceRegistration
        from ab.org.allbinary.input.automation.InputAutomationJFrame import InputAutomationJFrame
        self.logUtil.putF(self.commonStrings.START, self, "getService")
        return InputAutomationJFrame.getInstance()
    

    @java_hints(bundle="Bundle", registration="ServiceRegistration", service="object")
    def ungetService(self, bundle, registration, service):
        from ab.org.osgi.framework.Bundle import Bundle
        from ab.org.osgi.framework.ServiceRegistration import ServiceRegistration
        pass
# from org.osgi.framework.Bundle import Bundle
# from org.osgi.framework.ServiceRegistration import ServiceRegistration
# from org.allbinary.input.automation.InputAutomationJFrame import InputAutomationJFrame
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _InputAutomationServiceFactory_inputAutomationServiceFactory():
    return InputAutomationServiceFactory()

lazy_static(InputAutomationServiceFactory, "inputAutomationServiceFactory", _InputAutomationServiceFactory_inputAutomationServiceFactory)

