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
# package org.allbinary.input.automation.configuration

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class InputAutomationConfigurationFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.inputAutomationConfiguration = None
    

    @staticmethod
    def getInstance():
        return InputAutomationConfigurationFactory.instance
    

    def __init__(self):
        InputAutomationConfigurationFactory._init_fields(self)
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface")
    def init(self, abeClientInformation):
        from ab.org.allbinary.input.automation.configuration.InputAutomationConfiguration import InputAutomationConfiguration
        from ab.org.allbinary.input.automation.configuration.InputAutomationConfiguration import InputAutomationConfiguration
        from ab.java.io.File import File
        from ab.java.io.FileInputStream import FileInputStream
        from ab.java.util.List import List
        from ab.org.allbinary.input.automation.module.configuration.InputAutomationModuleConfiguration import InputAutomationModuleConfiguration
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        logUtil = LogUtil.getInstance()
        commonStrings = CommonStrings.getInstance()
        INPUT_AUTOMATION_CONFIGURATION = "InputAutomationConfiguration"
        file = InputAutomationConfiguration.getFile()
        if java_predicate(file, "isFile"):
            logUtil.putF("LoadingConfiguration", INPUT_AUTOMATION_CONFIGURATION, commonStrings.INIT)
            jaxbContext = JAXBContext.newInstance(InputAutomationConfiguration)
            unmarshaller = jaxbContext.createUnmarshaller()
            root = unmarshaller.unmarshal(StreamSource(FileInputStream(file)), InputAutomationConfiguration)
            self.inputAutomationConfiguration = root.getValue()
            inputAutomationModuleConfigurationList = self.inputAutomationConfiguration.getInputAutomationModuleConfigurationList()
            logUtil.putF("isInstalled: " + java_str(java_predicate(self.inputAutomationConfiguration, "isInstalled")) + " inputAutomationModuleConfigurationList: " + java_str(inputAutomationModuleConfigurationList), INPUT_AUTOMATION_CONFIGURATION, commonStrings.INIT)
            if inputAutomationModuleConfigurationList is not None:
                size = inputAutomationModuleConfigurationList.size()
                inputAutomationModuleConfiguration = None
                for index in range(0, size):
                    inputAutomationModuleConfiguration = inputAutomationModuleConfigurationList.get(index)
                    inputAutomationModuleConfiguration.init(abeClientInformation)
            logUtil.putF("LoadedConfiguration", INPUT_AUTOMATION_CONFIGURATION, commonStrings.INIT)
        else:
            logUtil.putF("New Configuration", INPUT_AUTOMATION_CONFIGURATION, commonStrings.INIT)
            self.inputAutomationConfiguration = InputAutomationConfiguration()
# from java.io.File import File
# from java.io.FileInputStream import FileInputStream
# from java.util.List import List
# from javax.xml.bind.JAXBContext import JAXBContext
# from javax.xml.bind.JAXBElement import JAXBElement
# from javax.xml.bind.Unmarshaller import Unmarshaller
# from javax.xml.transform.stream.StreamSource import StreamSource
# from org.allbinary.input.automation.module.configuration.InputAutomationModuleConfiguration import InputAutomationModuleConfiguration
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.string.CommonStrings import CommonStrings


def _InputAutomationConfigurationFactory_instance():
    return InputAutomationConfigurationFactory()

lazy_static(InputAutomationConfigurationFactory, "instance", _InputAutomationConfigurationFactory_instance)

