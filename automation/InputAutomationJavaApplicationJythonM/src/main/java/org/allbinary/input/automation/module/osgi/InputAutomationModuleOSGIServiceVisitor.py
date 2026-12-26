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
# package org.allbinary.input.automation.module.osgi

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.osgi.OSGIServiceVisitorInterface import OSGIServiceVisitorInterface


class InputAutomationModuleOSGIServiceVisitor(OSGIServiceVisitorInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
    

    def __init__(self):
        InputAutomationModuleOSGIServiceVisitor._init_fields(self)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(anyType="object")
    def visit_j1_1(self, anyType):
        from ab.org.allbinary.osgi.OSGIServiceInterface import OSGIServiceInterface
        return (getattr(self, "visit_j1_2", self.visit) if type(self).__name__ == "InputAutomationModuleOSGIServiceVisitor" else self.visit)(anyType)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(osgiServiceInterface="OSGIServiceInterface")
    def visit_j1_2(self, osgiServiceInterface):
        from ab.bundle.input.automation.module.InputAutomationModuleService import InputAutomationModuleService
        from ab.org.allbinary.input.automation.InputAutomationJFrame import InputAutomationJFrame
        from ab.org.allbinary.input.automation.configuration.InputAutomationConfigurationUtil import InputAutomationConfigurationUtil
        from ab.org.allbinary.input.automation.module.InputAutomationModuleFactoryInterface import InputAutomationModuleFactoryInterface
        from ab.org.allbinary.osgi.OSGIServiceInterface import OSGIServiceInterface
        try:
            inputAutomationModuleService = osgiServiceInterface
            inputAutomationModuleInterfaceArray = inputAutomationModuleService.getInputAutomationModuleInterfaceArray()
            for index in range(0, len(inputAutomationModuleInterfaceArray)):
                InputAutomationJFrame.getInstance().onAdd(InputAutomationConfigurationUtil.getChangeEvent(inputAutomationModuleInterfaceArray[index]))
            return True
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "visit", e)
            return False

    def visit(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "OSGIServiceInterface" for base in type(args[0]).__mro__)):
            return InputAutomationModuleOSGIServiceVisitor.__dict__["visit_j1_2"].__get__(self, InputAutomationModuleOSGIServiceVisitor)(*args)
        if len(args) == 1:
            return InputAutomationModuleOSGIServiceVisitor.__dict__["visit_j1_1"].__get__(self, InputAutomationModuleOSGIServiceVisitor)(*args)
        implementation = InputAutomationModuleOSGIServiceVisitor.__dict__.get("visit_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, InputAutomationModuleOSGIServiceVisitor)(*args)
        return super(InputAutomationModuleOSGIServiceVisitor, self).visit(*args)
# from bundle.input.automation.module.InputAutomationModuleService import InputAutomationModuleService
# from org.allbinary.input.automation.InputAutomationJFrame import InputAutomationJFrame
# from org.allbinary.input.automation.configuration.InputAutomationConfigurationUtil import InputAutomationConfigurationUtil
# from org.allbinary.input.automation.module.InputAutomationModuleFactoryInterface import InputAutomationModuleFactoryInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.osgi.OSGIServiceInterface import OSGIServiceInterface
# from org.allbinary.string.CommonStrings import CommonStrings


