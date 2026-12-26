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
# package views.business.context.modules.storefront.customizer.template.objectConfig

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.views.business.context.modules.storefront.customizer.template.objectConfig.NoTemplateTransformInfoObjectConfig import NoTemplateTransformInfoObjectConfig


@java_inherited_overloads
class InsertTemplateCustomizerTransformInfoObjectConfig(NoTemplateTransformInfoObjectConfig):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()

    def __init__(self, *args):
        if len(args) == 1:
            InsertTemplateCustomizerTransformInfoObjectConfig._constructor1(self, *args)
        elif len(args) == 2:
            InsertTemplateCustomizerTransformInfoObjectConfig._constructor2(self, *args)
        elif len(args) == 3:
            InsertTemplateCustomizerTransformInfoObjectConfig._constructor3(self, *args)
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def _constructor1(self, transformInfoInterface):
        InsertTemplateCustomizerTransformInfoObjectConfig._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(InsertTemplateCustomizerTransformInfoObjectConfig, self).__init__(transformInfoInterface)
        InsertTemplateCustomizerTransformInfoObjectConfig._init_fields(self)
    

    @java_hints(transformInfoInterface="TransformInfoInterface", document="Document")
    def _constructor2(self, transformInfoInterface, document):
        InsertTemplateCustomizerTransformInfoObjectConfig._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.w3c.dom.Document import Document
        super(InsertTemplateCustomizerTransformInfoObjectConfig, self).__init__(transformInfoInterface, document)
        InsertTemplateCustomizerTransformInfoObjectConfig._init_fields(self)
        self.setDocument(self.generate(self.toXmlDoc()))
    

    @java_hints(transformInfoInterface="TransformInfoInterface", name="str", type_="str")
    def _constructor3(self, transformInfoInterface, name, type_):
        InsertTemplateCustomizerTransformInfoObjectConfig._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(InsertTemplateCustomizerTransformInfoObjectConfig, self).__init__(transformInfoInterface, name, type_)
        InsertTemplateCustomizerTransformInfoObjectConfig._init_fields(self)
        self.setDocument(self.generate(self.toXmlDoc()))
    

    # throws Exception
    @java_hints(aParentViewName="str")
    def set(self, aParentViewName):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoDomNodeView import TransformInfoDomNodeView
        from ab.org.allbinary.logic.visual.transform.info.TransformInfosData import TransformInfosData
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("Setting: " + (aParentViewName if aParentViewName is not None else "null"), self, "set()")
        document = self.toXmlDoc()
        parentComponentsNodeList = document.getElementsByTagName(TransformInfosData.getInstance().NAME)
        if parentComponentsNodeList is not None and parentComponentsNodeList.getLength() > 0:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("Replacing", self, "set()")
            componentNode = parentComponentsNodeList.item(0).getChildNodes().item(0)
            if componentNode is not None:
                document.removeChild(componentNode)
            parentComponentsNodeList.item(0).appendChild(TransformInfoDomNodeView(aParentViewName).toXmlNode(document))
        else:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("Setting", self, "set()")
            objectConfigNode = document.getElementsByTagName(TransformInfoObjectConfigData.getInstance().NAME).item(0)
            parentComponentsNode = document.createElement(TransformInfosData.getInstance().NAME)
            objectConfigNode.appendChild(parentComponentsNode)
            transformInfoDomNodeView = TransformInfoDomNodeView(aParentViewName)
            parentComponentsNode.appendChild(transformInfoDomNodeView.toXmlNode(document))
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.visual.transform.info.TransformInfoDomNodeView import TransformInfoDomNodeView
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.logic.visual.transform.info.TransformInfosData import TransformInfosData
# from org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


