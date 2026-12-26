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
# package org.allbinary.logic.visual.transform.info.dom

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class TransformInfoPropertiesDocument(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "document" not in vars(self): self.document = None
    

    @java_hints(filePath="str")
    def __init__(self, filePath):
        from ab.org.allbinary.data.tree.dom.document.DomDocumentFileHelper import DomDocumentFileHelper
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        TransformInfoPropertiesDocument._init_fields(self)
        xmlFile = AbFile.createAbFile(filePath)
        self.document = DomDocumentFileHelper.createDocument(xmlFile)
    

    def toTransformInfoPropertiesHashMap(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoProperties import TransformInfoProperties
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoPropertiesFactory import TransformInfoPropertiesFactory
        from ab.org.allbinary.logic.visual.transform.info.TransformInfosData import TransformInfosData
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            transformInfoPropertiesHashMap = StdUtil.getInstance().createHashMap()
            transformInfosNode = self.document.getElementsByTagName(TransformInfosData.getInstance().NAME).item(0)
            transformInfosChildNodeList = transformInfosNode.getChildNodes()
            transformInfoNodeVector = DomSearchHelper.getAllNodes(TransformInfoData.getInstance().NAME, transformInfosChildNodeList)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("Size: " + unicode(transformInfoNodeVector.size()), self, "toTransformInfoPropertiesHashMap()")
            size = transformInfoNodeVector.size()
            node = None
            transformInfoProperties = None
            for index in range(0, size):
                node = transformInfoNodeVector.get(index)
                transformInfoProperties = TransformInfoPropertiesFactory.getInstance().getInstance(node)
                transformInfoPropertiesHashMap.put(transformInfoProperties.getName(), transformInfoProperties)
            return transformInfoPropertiesHashMap
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                commonStrings = CommonStrings.getInstance()
                self.logUtil.put(commonStrings.EXCEPTION, self, "toTransformInfoPropertiesHashMap()", e)
            return None
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.document.DomDocumentFileHelper import DomDocumentFileHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
# from org.allbinary.logic.visual.transform.info.TransformInfoProperties import TransformInfoProperties
# from org.allbinary.logic.visual.transform.info.TransformInfoPropertiesFactory import TransformInfoPropertiesFactory
# from org.allbinary.logic.visual.transform.info.TransformInfosData import TransformInfosData
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


