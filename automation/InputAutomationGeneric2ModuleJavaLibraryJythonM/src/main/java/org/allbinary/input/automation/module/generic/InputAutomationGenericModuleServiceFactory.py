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
# package org.allbinary.input.automation.module.generic

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.input.automation.module.osgi.InputAutomationModuleServiceFactory import InputAutomationModuleServiceFactory


@java_inherited_overloads
class InputAutomationGenericModuleServiceFactory(InputAutomationModuleServiceFactory):
    inputAutomationGenericModuleServiceFactory = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    def __init__(self):
        InputAutomationGenericModuleServiceFactory._java_defaults(self)
        from ab.org.allbinary.input.automation.module.generic.GenericModuleFactory import GenericModuleFactory
        from ab.org.allbinary.input.automation.module.InputAutomationModuleFactoryInterface import InputAutomationModuleFactoryInterface
        super(InputAutomationGenericModuleServiceFactory, self).__init__()
        InputAutomationGenericModuleServiceFactory._init_fields(self)
        try:
            inputAutomationModuleInterfaceArray = [None] * (1)
            inputAutomationModuleInterfaceArray[0] = GenericModuleFactory()
            self.setInputAutomationModuleInterfaceArray(inputAutomationModuleInterfaceArray)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.CONSTRUCTOR, e)
    

    @staticmethod
    def getInstance():
        return InputAutomationGenericModuleServiceFactory.inputAutomationGenericModuleServiceFactory
# from org.allbinary.input.automation.module.InputAutomationModuleFactoryInterface import InputAutomationModuleFactoryInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


def _InputAutomationGenericModuleServiceFactory_inputAutomationGenericModuleServiceFactory():
    return InputAutomationGenericModuleServiceFactory()

lazy_static(InputAutomationGenericModuleServiceFactory, "inputAutomationGenericModuleServiceFactory", _InputAutomationGenericModuleServiceFactory_inputAutomationGenericModuleServiceFactory)

