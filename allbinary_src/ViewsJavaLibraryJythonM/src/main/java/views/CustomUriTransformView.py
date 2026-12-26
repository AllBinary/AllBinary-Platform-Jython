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
# package views

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.visual.transform.TransformInterface import TransformInterface


class CustomUriTransformView(TransformInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.system.security.licensing.ServiceClientInformationInterfaceFactory import ServiceClientInformationInterfaceFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.abeClientInformation = ServiceClientInformationInterfaceFactory.getInstance()
        if "transformInfoInterface" not in vars(self): self.transformInfoInterface = None
        if "transformDocumentInterface" not in vars(self): self.transformDocumentInterface = None
        self.NO_TYPE = 0
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def __init__(self, transformInfoInterface):
        from ab.org.allbinary.logic.visual.transform.data.TransformDocumentFactory import TransformDocumentFactory
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        CustomUriTransformView._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("View Name: " + (_js if [_js for _js in (transformInfoInterface.getName(),)][0] is not None else "null"), self, self.commonStrings.CONSTRUCTOR)
        self.setTransformInfoInterface(transformInfoInterface)
        self.setTransformDocumentInterface(TransformDocumentFactory.getInstance())
    

    def getTypeId(self):
        return self.NO_TYPE
    

    def getTransformInfoInterface(self):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        return self.transformInfoInterface
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def setTransformInfoInterface(self, transformInfoInterface):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        self.transformInfoInterface = transformInfoInterface
    

    def getTransformDocumentInterface(self):
        from ab.org.allbinary.logic.visual.transform.data.TransformDocumentInterface import TransformDocumentInterface
        return self.transformDocumentInterface
    

    @java_hints(transformDocumentInterface="TransformDocumentInterface")
    def setTransformDocumentInterface(self, transformDocumentInterface):
        from ab.org.allbinary.logic.visual.transform.data.TransformDocumentInterface import TransformDocumentInterface
        self.transformDocumentInterface = transformDocumentInterface
    

    def toXmlDoc(self):
        from ab.org.w3c.dom.Document import Document
        return self.transformDocumentInterface.getDoc()
    

    # throws Exception
    def getDoc(self):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        document = self.getTransformInfoInterface().getDataDocument()
        dataNode = self.getTransformDocumentInterface().getDoc().importNode(document.getFirstChild(), True)
        if dataNode is not None:
            self.getTransformDocumentInterface().getBaseNode().appendChild(dataNode)
        return self.getTransformDocumentInterface().getDoc()
    

    # throws Exception
    def view(self):
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.allbinary.logic.visual.transform.TransformInfoCustomUriTransformer import TransformInfoCustomUriTransformer
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            success = XmlDocumentHelper.toString(self.getDoc())
            result = TransformInfoCustomUriTransformer(self.abeClientInformation, self.getTransformInfoInterface()).translate(success)
            return result
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "view()", e)
            raise e
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.ServiceClientInformationInterfaceFactory import ServiceClientInformationInterfaceFactory
# from org.allbinary.logic.visual.transform.TransformInfoCustomUriTransformer import TransformInfoCustomUriTransformer
# from org.allbinary.logic.visual.transform.data.TransformDocumentFactory import TransformDocumentFactory
# from org.allbinary.logic.visual.transform.data.TransformDocumentInterface import TransformDocumentInterface
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


