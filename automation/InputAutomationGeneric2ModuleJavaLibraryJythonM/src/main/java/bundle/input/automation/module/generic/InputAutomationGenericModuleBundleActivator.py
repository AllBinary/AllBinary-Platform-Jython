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
# package bundle.input.automation.module.generic

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.input.automation.module.osgi.InputAutomationModuleBundleActivator import InputAutomationModuleBundleActivator


@java_inherited_overloads
class InputAutomationGenericModuleBundleActivator(InputAutomationModuleBundleActivator):
    

    def __init__(self):
        super(InputAutomationGenericModuleBundleActivator, self).__init__()
    

    # throws Exception
    def init(self):
        from ab.org.allbinary.input.automation.module.generic.InputAutomationGenericModuleServiceFactory import InputAutomationGenericModuleServiceFactory
        inputAutomationGenericModuleServiceFactory = InputAutomationGenericModuleServiceFactory.getInstance()
        self.setInputAutomationModuleInterface(inputAutomationGenericModuleServiceFactory.getInputAutomationModuleInterfaceArray())
        self.setServiceFactory(inputAutomationGenericModuleServiceFactory)
# from org.allbinary.input.automation.module.generic.InputAutomationGenericModuleServiceFactory import InputAutomationGenericModuleServiceFactory


