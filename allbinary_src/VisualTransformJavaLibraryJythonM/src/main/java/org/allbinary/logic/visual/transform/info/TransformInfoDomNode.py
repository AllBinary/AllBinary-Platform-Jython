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
# package org.allbinary.logic.visual.transform.info

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class TransformInfoDomNode(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "transformInfoInterface" not in vars(self): self.transformInfoInterface = None
        if "mappedName" not in vars(self): self.mappedName = None

    def __init__(self, *args):
        if len(args) == 1:
            TransformInfoDomNode.__jconstructor1(self, *args)
        elif len(args) == 2:
            TransformInfoDomNode.__jconstructor2(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "Node" for base in type(args[0]).__mro__)):
            TransformInfoDomNode._constructor1_1(self, *args)
        else:
            TransformInfoDomNode._constructor1_2(self, *args)

    def __jconstructor2(self, *args):
        if True and (args[0] is None or any(base.__name__ == "TransformInfoInterface" for base in type(args[0]).__mro__)) and (args[1] is None or isinstance(args[1], basestring)):
            TransformInfoDomNode._constructor2_1(self, *args)
        else:
            TransformInfoDomNode._constructor2_2(self, *args)
    

    @java_hints(node="Node")
    def _constructor1_1(self, node):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        from ab.org.allbinary.logic.visual.transform.info.TransformInfo import TransformInfo
        from ab.org.allbinary.logic.visual.transform.info.TransformInfo import TransformInfo
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.w3c.dom.Attr import Attr
        from ab.org.w3c.dom.NamedNodeMap import NamedNodeMap
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        TransformInfoDomNode._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("Constructing TransformInfo From TransformInfoDomNode: " + (_js if [_js for _js in (node.getNodeName(),)][0] is not None else "null"), self, "TransformInfoDomNode(Node node)")
        transformInfoData = TransformInfoData.getInstance()
        attributes = node.getAttributes()
        attrNode = attributes.getNamedItem(transformInfoData.NAME)
        name = attrNode.getValue()
        nodeList = node.getChildNodes()
        if nodeList.getLength() > 1:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                stringBuffer = StringMaker()
                stringBuffer.append("Constructing Complete TransformInfo Node For: ")
                stringBuffer.append(name)
                stringBuffer.append(" with ")
                stringBuffer.appendint(int(nodeList.getLength()))
                stringBuffer.append(" children")
                self.logUtil.putF(unicode(stringBuffer), self, "TransformInfoObjectConfigComponent(Node node)")
            objectFileNameNode = DomSearchHelper.getNode(transformInfoData.OBJECTFILENAME, nodeList)
            objectFileName = DomNodeHelper.getTextNodeValue(objectFileNameNode)
            objectConfigFileNameNode = DomSearchHelper.getNode(transformInfoData.OBJECTCONFIGFILENAME, nodeList)
            objectConfigFileName = DomNodeHelper.getTextNodeValue(objectConfigFileNameNode)
            templateFileNameNode = DomSearchHelper.getNode(transformInfoData.TEMPLATEFILENAME, nodeList)
            templateFileName = DomNodeHelper.getTextNodeValue(templateFileNameNode)
            dataFileNameNode = DomSearchHelper.getNode(transformInfoData.DATAFILENAME, nodeList)
            dataFileName = DomNodeHelper.getTextNodeValue(dataFileNameNode)
            self.transformInfoInterface = TransformInfo(name, objectFileName, objectConfigFileName, templateFileName, dataFileName)
        else:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                stringBuffer = StringMaker()
                stringBuffer.append("Constructing Partial TransformInfo Node For: ")
                stringBuffer.append(name)
                stringBuffer.append(" with ")
                stringBuffer.appendint(int(nodeList.getLength()))
                stringBuffer.append(" children")
                self.logUtil.putF(unicode(stringBuffer), self, "TransformInfoObjectConfigComponent(Node node)")
            self.transformInfoInterface = TransformInfo(name)
        templateAttrNode = attributes.getNamedItem(transformInfoData.MAPPED)
        if templateAttrNode is not None:
            self.mappedName = templateAttrNode.getValue()
        else:
            self.mappedName = self.getTransformInfoInterface().getName()
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def _constructor1_2(self, transformInfoInterface):
        TransformInfoDomNode._init_fields(self)
        self.transformInfoInterface = transformInfoInterface
        self.mappedName = transformInfoInterface.getName()
    

    @java_hints(transformInfoInterface="TransformInfoInterface", mappedName="str")
    def _constructor2_1(self, transformInfoInterface, mappedName):
        TransformInfoDomNode._init_fields(self)
        self.transformInfoInterface = transformInfoInterface
        self.mappedName = mappedName
    

    @java_hints(name="str", mappedName="str")
    def _constructor2_2(self, name, mappedName):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfo import TransformInfo
        TransformInfoDomNode._init_fields(self)
        self.transformInfoInterface = TransformInfo(name)
        self.mappedName = mappedName
    

    def getTransformInfoInterface(self):
        return self.transformInfoInterface
    

    def getMappedName(self):
        return self.mappedName
    

    def getReplaceKey(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        stringBuffer = StringMaker()
        stringBuffer.append("<transform:component name=\"")
        stringBuffer.append("body")
        stringBuffer.append("\"/>")
        key = unicode(stringBuffer)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("Component Key: " + (key if key is not None else "null"), self, "getReplaceKey()")
        return key
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.w3c.dom.Attr import Attr
# from org.w3c.dom.NamedNodeMap import NamedNodeMap
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


