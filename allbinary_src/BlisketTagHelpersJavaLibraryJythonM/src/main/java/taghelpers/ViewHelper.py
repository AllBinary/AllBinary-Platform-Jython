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
# package taghelpers

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.logic.visual.transform.TransformInterface import TransformInterface


class ViewHelper(TransformInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.system.security.licensing.ServiceClientInformationInterfaceFactory import ServiceClientInformationInterfaceFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.abeClientInformation = ServiceClientInformationInterfaceFactory.getInstance()
        if "componentInterface" not in vars(self): self.componentInterface = None
        self.NO_TYPE = 0
    

    @java_hints(hashMap="HashMap", pageContext="PageContext")
    def __init__(self, hashMap, pageContext):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.visual.transform.TransformFactory import TransformFactory
        ViewHelper._init_fields(self)
        self.componentInterface = TransformFactory.getInstance().getInstance(self.abeClientInformation, hashMap, pageContext)
    

    def getTypeId(self):
        return self.NO_TYPE
    

    # throws Exception
    def view(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            return self.componentInterface.view()
        except Exception as e:
            error = "Failed to View: "
            if self.componentInterface is not None:
                error = error if error is not None else "null"; error += java_str(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self.componentInterface)))
            else:
                error = error if error is not None else "null"; error += "Unknown"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "view()", e)
            raise e
    

    # throws Exception
    def toXmlDoc(self):
        from ab.org.w3c.dom.Document import Document
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            raise Exception("Hmm: " + java_str(self.componentInterface.getTransformDocumentInterface().getDoc()))
        except Exception as e:
            error = "Failed to View: "
            if self.componentInterface is not None:
                error = error if error is not None else "null"; error += java_str(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self.componentInterface)))
            else:
                error = error if error is not None else "null"; error += "Unknown"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "view()", e)
            raise e
    

    def getViewObject(self):
        return self.componentInterface
    

    # throws Exception
    def getTransformInfoInterface(self):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        return self.componentInterface.getTransformInfoInterface()
    

    def getTransformDocumentInterface(self):
        from ab.org.allbinary.logic.visual.transform.data.TransformDocumentInterface import TransformDocumentInterface
        return None
    

    @java_hints(viewDocumentInterface="TransformDocumentInterface")
    def setTransformDocumentInterface(self, viewDocumentInterface):
        from ab.org.allbinary.logic.visual.transform.data.TransformDocumentInterface import TransformDocumentInterface
        return
# from java.util.HashMap import HashMap
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.ServiceClientInformationInterfaceFactory import ServiceClientInformationInterfaceFactory
# from org.allbinary.logic.visual.transform.TransformFactory import TransformFactory
# from org.allbinary.logic.visual.transform.data.TransformDocumentInterface import TransformDocumentInterface
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


