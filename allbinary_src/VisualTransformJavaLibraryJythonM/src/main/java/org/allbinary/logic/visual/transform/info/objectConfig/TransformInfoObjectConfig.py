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
# package org.allbinary.logic.visual.transform.info.objectConfig

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigInterface import TransformInfoObjectConfigInterface


class TransformInfoObjectConfig(TransformInfoObjectConfigInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "ownerTransformInfoInterface" not in vars(self): self.ownerTransformInfoInterface = None
        if "document" not in vars(self): self.document = None
        if "outputTypeName" not in vars(self): self.outputTypeName = None

    def __init__(self, *args):
        if len(args) == 1:
            TransformInfoObjectConfig._constructor1(self, *args)
        elif len(args) == 2:
            TransformInfoObjectConfig._constructor2(self, *args)
        elif len(args) == 3:
            TransformInfoObjectConfig._constructor3(self, *args)
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def _constructor1(self, transformInfoInterface):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        TransformInfoObjectConfig._init_fields(self)
        self.ownerTransformInfoInterface = transformInfoInterface
        self.createDocument()
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            stringBuffer = StringMaker()
            stringBuffer.append("TransformInfo: ")
            if self.ownerTransformInfoInterface is not None:
                stringBuffer.append(self.ownerTransformInfoInterface.getName())
            else:
                stringBuffer.append("No Owner!?#@")
            stringBuffer.append("\nConstructed with document: ")
            stringBuffer.append(unicode(self))
            self.logUtil.putF(unicode(stringBuffer), self, "Constructor(TransformInfoInterface)")
    

    @java_hints(transformInfoInterface="TransformInfoInterface", document="Document")
    def _constructor2(self, transformInfoInterface, document):
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.logic.io.OutputTypeData import OutputTypeData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        TransformInfoObjectConfig._init_fields(self)
        self.ownerTransformInfoInterface = transformInfoInterface
        self.document = document
        node = DomSearchHelper.getNodeNoThrow(OutputTypeData.getInstance().NAME, self.getRootNode().getChildNodes())
        if node is not None:
            self.setOutputTypeName(DomNodeHelper.getTextNodeValue(node))
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            stringBuffer = StringMaker()
            stringBuffer.append("TransformInfo: ")
            if self.ownerTransformInfoInterface is not None:
                stringBuffer.append(self.ownerTransformInfoInterface.getName())
            else:
                stringBuffer.append("No Owner!?#@")
            stringBuffer.append("\nConstructed with document: ")
            stringBuffer.append(unicode(self))
            self.logUtil.putF(unicode(stringBuffer), self, "Constructor(TransformInfoInterface, Document)")
    

    @java_hints(transformInfoInterface="TransformInfoInterface", name="str", type_="str")
    def _constructor3(self, transformInfoInterface, name, type_):
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.w3c.dom.Attr import Attr
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        TransformInfoObjectConfig._init_fields(self)
        self.ownerTransformInfoInterface = transformInfoInterface
        self.createDocument()
        configNameAttr = self.document.createAttribute(TransformInfoObjectConfigData.getInstance().NAME)
        configNameAttr.setValue(name)
        objectConfigNode = self.document.getElementsByTagName(TransformInfoObjectConfigData.getInstance().NAME).item(0)
        objectConfigNode.appendChild(configNameAttr)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            stringBuffer = StringMaker()
            stringBuffer.append("TransformInfo: ")
            if self.ownerTransformInfoInterface is not None:
                stringBuffer.append(self.ownerTransformInfoInterface.getName())
            else:
                stringBuffer.append("No Owner!?#@")
            stringBuffer.append("\nConstructed with document: ")
            stringBuffer.append(unicode(self))
            self.logUtil.putF(unicode(stringBuffer), self, "Constructor(TransformInfoInterface, name, type)")
    

    def createDocument(self):
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.w3c.dom.Node import Node
        self.document = DomDocumentHelper.create()
        objectConfigNode = self.document.createElement(TransformInfoObjectConfigData.getInstance().NAME)
        self.document.appendChild(objectConfigNode)
    

    def getTransformInfoInterface(self):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        return self.ownerTransformInfoInterface
    

    # throws Exception
    def toXmlDoc(self):
        from ab.org.w3c.dom.Document import Document
        return self.document
    

    @java_hints(document="Document")
    def setDocument(self, document):
        from ab.org.w3c.dom.Document import Document
        self.document = document
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def containsView(self, transformInfoInterface):
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.w3c.dom.Attr import Attr
        from ab.org.w3c.dom.NamedNodeMap import NamedNodeMap
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        objectConfigNode = self.document.getElementsByTagName(TransformInfoObjectConfigData.getInstance().NAME).item(0)
        viewNodeList = objectConfigNode.getChildNodes()
        numberOfViews = viewNodeList.getLength()
        for index in range(0, numberOfViews):
            viewNode = viewNodeList.item(index)
            viewAttributes = viewNode.getAttributes()
            attrNode = viewAttributes.getNamedItem(TransformInfoData.getInstance().NAME)
            if java_compare_to(transformInfoInterface.getName(), attrNode.getValue()) == 0:
                return True
        return False
    

    # throws Exception
    def getTemplateAttributes(self):
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
        from ab.org.w3c.dom.NamedNodeMap import NamedNodeMap
        from ab.org.w3c.dom.Node import Node
        componentNode = self.document.getElementsByTagName(TransformInfoObjectConfigData.getInstance().NAME).item(0)
        return componentNode.getAttributes()
    

    # throws Exception
    def getName(self):
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
        from ab.org.w3c.dom.Attr import Attr
        attrNode = self.getTemplateAttributes().getNamedItem(TransformInfoObjectConfigData.getInstance().NAME)
        return attrNode.getValue()
    

    # throws Exception
    @java_hints(name="str")
    def setName(self, name):
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
        from ab.org.w3c.dom.Attr import Attr
        attrNode = self.getTemplateAttributes().getNamedItem(TransformInfoObjectConfigData.getInstance().NAME)
        attrNode.setValue(name)
    

    # throws Exception
    @java_hints(nodeName="str")
    def getNodeVector(self, nodeName):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        from ab.org.w3c.dom.NodeList import NodeList
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        componentsNodeList = self.document.getElementsByTagName(nodeName)
        if componentsNodeList is not None and componentsNodeList.getLength() > 0:
            viewNodeVector = DomSearchHelper.getAllNodes(TransformInfoData.getInstance().NAME, componentsNodeList.item(0).getChildNodes())
            numberOfViews = viewNodeVector.size()
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                stringBuffer = StringMaker()
                stringBuffer.append("Number Of ")
                stringBuffer.append(nodeName)
                stringBuffer.append(" Nodes: ")
                stringBuffer.appendint(numberOfViews)
                self.logUtil.putF(unicode(stringBuffer), self, "getNodeVector(nodename)")
            return viewNodeVector
        return BasicArrayListD()
    

    # throws Exception
    @java_hints(nodeName="str")
    def getTransformDomNodes_j1(self, nodeName):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoDomNode import TransformInfoDomNode
        from ab.org.w3c.dom.Node import Node
        viewVector = BasicArrayListD()
        viewNodeVector = self.getNodeVector(nodeName)
        size = viewNodeVector.size()
        for index in range(0, size):
            viewNode = viewNodeVector.get(index)
            viewVector.add(TransformInfoDomNode(viewNode))
        return viewVector
    

    # throws Exception
    @java_hints(nodeName="str")
    def getTransforms_j1(self, nodeName):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoDomNode import TransformInfoDomNode
        from ab.org.w3c.dom.Node import Node
        viewVector = BasicArrayListD()
        viewNodeVector = self.getNodeVector(nodeName)
        size = viewNodeVector.size()
        for index in range(0, size):
            viewNode = viewNodeVector.get(index)
            viewVector.add(TransformInfoDomNode(viewNode).getTransformInfoInterface())
        return viewVector
    

    # throws Exception
    @java_hints(group="str")
    def getTransformsGroup(self, group):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoDomNode import TransformInfoDomNode
        from ab.org.allbinary.logic.visual.transform.info.TransformInfosData import TransformInfosData
        from ab.org.w3c.dom.Attr import Attr
        from ab.org.w3c.dom.NamedNodeMap import NamedNodeMap
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("Started: " + (group if group is not None else "null"), self, "getTransformsGroup()")
        viewVector = BasicArrayListD()
        GROUP = TransformInfosData.getInstance().GROUP
        componentsNodeList = self.document.getElementsByTagName(GROUP)
        if componentsNodeList is not None and componentsNodeList.getLength() > 0:
            componentsNode = componentsNodeList.item(0)
            length = componentsNodeList.getLength()
            for index in range(0, length):
                node = componentsNodeList.item(index)
                attributes = node.getAttributes()
                attrNode = attributes.getNamedItem(GROUP)
                value = attrNode.getValue()
                if java_compare_to(value, group) == 0:
                    componentsNode = node
                    break
            viewNodeVector = DomSearchHelper.getAllNodes(TransformInfoData.getInstance().NAME, componentsNode.getChildNodes())
            numberOfViews = viewNodeVector.size()
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("Number Of Nodes: " + unicode(numberOfViews), self, "getTransformsGroup()")
            size = viewNodeVector.size()
            for index in range(0, size):
                viewNode = viewNodeVector.get(index)
                viewVector.add(TransformInfoDomNode(viewNode))
        else:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                if componentsNodeList is None:
                    self.logUtil.putF("Number Of Nodes: NULL", self, "getTransformsGroup()")
                else:
                    self.logUtil.putF("Number Of Nodes: 0", self, "getTransformsGroup()")
        return viewVector
    

    # throws Exception
    def getTransformDomNodes_j0(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.visual.transform.info.TransformInfosData import TransformInfosData
        return self.getTransformDomNodes(TransformInfosData.getInstance().GROUP)

    def getTransformDomNodes(self, *args):
        implementation = TransformInfoObjectConfig.__dict__.get("getTransformDomNodes_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, TransformInfoObjectConfig)(*args)
        return super(TransformInfoObjectConfig, self).getTransformDomNodes(*args)
    

    # throws Exception
    def getTransforms_j0(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.visual.transform.info.TransformInfosData import TransformInfosData
        return self.getTransforms(TransformInfosData.getInstance().NAME)

    def getTransforms(self, *args):
        implementation = TransformInfoObjectConfig.__dict__.get("getTransforms_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, TransformInfoObjectConfig)(*args)
        return super(TransformInfoObjectConfig, self).getTransforms(*args)
    

    # throws Exception
    def getGroupTransforms(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.visual.transform.info.TransformInfosData import TransformInfosData
        return self.getTransforms(TransformInfosData.getInstance().GROUP)
    

    # throws Exception
    def getParentTransforms(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        return self.getTransforms(TransformInfoData.getInstance().PARENT)
    

    def getRootNode(self):
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
        from ab.org.w3c.dom.Node import Node
        return self.document.getElementsByTagName(TransformInfoObjectConfigData.getInstance().NAME).item(0)
    

    @java_hints(outputTypeName="str")
    def setOutputTypeName(self, outputTypeName):
        self.outputTypeName = outputTypeName
    

    # throws Exception
    def getOutputTypeName(self):
        return self.outputTypeName
    

    # throws Exception
    def getInputOutputTypeName(self):
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.logic.io.InputOutputTypeData import InputOutputTypeData
        from ab.org.w3c.dom.Node import Node
        node = DomSearchHelper.getNode(InputOutputTypeData.getInstance().NAME, self.getRootNode().getChildNodes())
        return DomNodeHelper.getTextNodeValue(node)
    

    # throws Exception
    def getInputOutputTypeFile(self):
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.logic.io.InputOutputTypeData import InputOutputTypeData
        from ab.org.w3c.dom.Node import Node
        node = DomSearchHelper.getNode(InputOutputTypeData.getInstance().FILE, self.getRootNode().getChildNodes())
        return DomNodeHelper.getTextNodeValue(node)
    

    # throws Exception
    def getImportUriPath(self):
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.logic.visual.transform.template.XslData import XslData
        from ab.org.w3c.dom.Node import Node
        node = DomSearchHelper.getNode(XslData.getInstance().ROOT_IMPORT_URI, self.getRootNode().getChildNodes())
        return DomNodeHelper.getTextNodeValue(node)
    

    def toString(self):
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if self.document is not None:
                return XmlDocumentHelper.toString(self.document)
            else:
                return None
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.putF("DOM Document error", self, self.commonStrings.TOSTRING)
            return None

    def __str__(self):
        return self.toString()
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.InputOutputTypeData import InputOutputTypeData
# from org.allbinary.logic.io.OutputTypeData import OutputTypeData
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
# from org.allbinary.logic.visual.transform.info.TransformInfoDomNode import TransformInfoDomNode
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.logic.visual.transform.info.TransformInfosData import TransformInfosData
# from org.allbinary.logic.visual.transform.template.XslData import XslData
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Attr import Attr
# from org.w3c.dom.Document import Document
# from org.w3c.dom.NamedNodeMap import NamedNodeMap
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


