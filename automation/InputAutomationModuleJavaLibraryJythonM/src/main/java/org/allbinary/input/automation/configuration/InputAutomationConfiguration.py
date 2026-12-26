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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


#name="inputAutomationConfiguration", 
class InputAutomationConfiguration(object):
    FILENAME = "InputAutomationConfig.xml"

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "installed" not in vars(self): self.installed = False
        if "inputAutomationModuleConfigurationList" not in vars(self): self.inputAutomationModuleConfigurationList = None
    

    def __init__(self):
        InputAutomationConfiguration._init_fields(self)
    

    @staticmethod
    def getFile():
        from ab.java.io.File import File
        return File(InputAutomationConfiguration.FILENAME)
    

    def isInstalled(self):
        return self.installed
    

    @java_hints(installed="bool")
    def setInstalled(self, installed):
        self.installed = installed
        self.logUtil.putF("Installed: " + java_str(installed), self, "setIntalled")
    

    def getInputAutomationModuleConfigurationList(self):
        from ab.java.util.List import List
        from ab.org.allbinary.input.automation.module.configuration.InputAutomationModuleConfiguration import InputAutomationModuleConfiguration
        return self.inputAutomationModuleConfigurationList
    

    # throws Exception
    def save(self):
        from ab.java.io.File import File
        from ab.org.allbinary.data.tree.dom.document.DomDocumentFileHelper import DomDocumentFileHelper
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.logic.io.file.FileUtil import FileUtil
        from ab.org.allbinary.logic.io.file.FileWrapperUtil import FileWrapperUtil
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.w3c.dom.Document import Document
        document = DomDocumentHelper.create()
        file = File(InputAutomationConfiguration.FILENAME)
        FileUtil.getInstance().copy(AbPath(file.getAbsolutePath(), StringUtil.getInstance().EMPTY_STRING), AbPath((_js if [_js for _js in (file.getAbsolutePath(),)][0] is not None else "null") + ".bak.xml", StringUtil.getInstance().EMPTY_STRING))
        jaxbContext = JAXBContext.newInstance(InputAutomationConfiguration)
        marshaller = jaxbContext.createMarshaller()
        marshaller.setProperty(Marshaller.JAXB_FORMATTED_OUTPUT, True)
        marshaller.marshal(self, document)
        DomDocumentFileHelper.save(FileWrapperUtil.wrapFile(file), document)
# from java.io.File import File
# from java.util.List import List
# from javax.xml.bind.JAXBContext import JAXBContext
# from javax.xml.bind.Marshaller import Marshaller
# from javax.xml.bind.annotation.XmlAccessType import XmlAccessType
# from javax.xml.bind.annotation.XmlAccessorType import XmlAccessorType
# from javax.xml.bind.annotation.XmlElement import XmlElement
# from javax.xml.bind.annotation.XmlRootElement import XmlRootElement
# from javax.xml.bind.annotation.XmlType import XmlType
# from org.allbinary.data.tree.dom.document.DomDocumentFileHelper import DomDocumentFileHelper
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.input.automation.module.configuration.InputAutomationModuleConfiguration import InputAutomationModuleConfiguration
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.file.FileUtil import FileUtil
# from org.allbinary.logic.io.file.FileWrapperUtil import FileWrapperUtil
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.w3c.dom.Document import Document


