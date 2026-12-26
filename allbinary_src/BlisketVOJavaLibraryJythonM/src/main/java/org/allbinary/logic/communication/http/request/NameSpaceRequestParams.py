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
# package org.allbinary.logic.communication.http.request

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.org.allbinary.logic.communication.http.request.RequestParams import RequestParams


#containing string values and other hashmaps of the like
@java_inherited_overloads
class NameSpaceRequestParams(RequestParams):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()

    def __init__(self, *args):
        if len(args) == 0:
            NameSpaceRequestParams._constructor0(self, *args)
        elif len(args) == 1:
            NameSpaceRequestParams.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "HttpServletRequest" for base in type(args[0]).__mro__)):
            NameSpaceRequestParams._constructor1_1(self, *args)
        else:
            NameSpaceRequestParams._constructor1_2(self, *args)
    

    def _constructor0(self):
        NameSpaceRequestParams._java_defaults(self)
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        super(NameSpaceRequestParams, self).__init__()
        NameSpaceRequestParams._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
            self.logUtil.putF("Constructing empty", self, self.commonStrings.CONSTRUCTOR)
    

    @java_hints(httpServletRequest="HttpServletRequest")
    def _constructor1_1(self, httpServletRequest):
        NameSpaceRequestParams._java_defaults(self)
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        super(NameSpaceRequestParams, self).__init__(httpServletRequest)
        NameSpaceRequestParams._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
            self.logUtil.putF("Constructing from HttpServletRequest", self, self.commonStrings.CONSTRUCTOR)
    

    @java_hints(pageContext="PageContext")
    def _constructor1_2(self, pageContext):
        NameSpaceRequestParams._java_defaults(self)
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        super(NameSpaceRequestParams, self).__init__(pageContext)
        NameSpaceRequestParams._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
            self.logUtil.putF("Constructing from PageContext", self, self.commonStrings.CONSTRUCTOR)
    

    # throws Exception
    @java_hints(document="Document", packageName="str", packagePropertiesHashMap="HashMap")
    def createPackageNode(self, document, packageName, packagePropertiesHashMap):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = document.createElement(packageName)
        propertyKeySet = packagePropertiesHashMap.keySet()
        propertyKeySetArray = propertyKeySet.toArray()
        size = len(propertyKeySetArray)
        for index in range(0, size):
            propertyName = propertyKeySetArray[index]
            propertyValue = packagePropertiesHashMap.get(propertyName)
            propertyNode = ModDomHelper.createTextNode(document, propertyName, propertyValue)
            node.appendChild(propertyNode)
        return node
    

    # throws Exception
    @java_hints(document="Document", nameSpaceRequestParam="NameSpaceRequestParam", packageName="str", packagePropertiesHashMap="HashMap")
    def createPackageMultiNode(self, document, nameSpaceRequestParam, packageName, packagePropertiesHashMap):
        from ab.org.allbinary.logic.communication.http.request.NameSpaceRequestParamData import NameSpaceRequestParamData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.data.tree.dom.DomData import DomData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        beginIndex = packageName.find('[')
        indexValue = java_substring(packageName, (_jw if [_jw for _jw in (beginIndex + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (len(packageName) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        multiElementPackage = java_substring(packageName, 0, beginIndex)
        selectedValue = nameSpaceRequestParam.getValue()
        propertyValue = packagePropertiesHashMap.get(DomData.VALUE)
        if java_compare_to(propertyValue, NameSpaceRequestParamData.VALUE) != 0:
            selectedValue = propertyValue
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
            self.logUtil.putF("\nAppending Multinode Element: " + (multiElementPackage if multiElementPackage is not None else "null") + "[" + (indexValue if indexValue is not None else "null") + "] " + (selectedValue if selectedValue is not None else "null"), self, "createPackageMultiNode")
        nextNode = getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, multiElementPackage, selectedValue)
        indexNode = ModDomHelper.createTextNode(document, DomData.INDEX, indexValue)
        nextNode.appendChild(indexNode)
        return nextNode
    

    # throws Exception
    @java_hints(rootElementPackage="str", packagePropertiesHashMap="HashMap", document="Document")
    def getRootNode(self, rootElementPackage, packagePropertiesHashMap, document):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        rootNode = DomSearchHelper.getNodeNoThrow(rootElementPackage, document.getChildNodes())
        if rootNode is None:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                self.logUtil.putF("\nAppending Document Root: " + "\nElementName: " + (rootElementPackage if rootElementPackage is not None else "null") + "\nProperties: " + (_js if [_js for _js in (unicode(packagePropertiesHashMap),)][0] is not None else "null"), self, "getRootNode")
            node = self.createPackageNode(document, rootElementPackage, packagePropertiesHashMap)
            document.appendChild(node)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                self.logUtil.putF("\nAppended Document Created: " + (_js if [_js for _js in (XmlDocumentHelper.toString(document),)][0] is not None else "null"), self, "getRootNode")
            return node
        else:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                self.logUtil.putF("\nUsing Existing Root Node", self, "getRootNode")
            return rootNode
    

    # throws Exception
    @java_hints(document="Document", node="Node", nextPackagePropertiesHashMap="HashMap")
    def addNewProperties(self, document, node, nextPackagePropertiesHashMap):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
            self.logUtil.putF(unicode(StringMaker().append("\nAdding Any New Properties: ").append(unicode(nextPackagePropertiesHashMap)).append("\nto node: ").append(node.getNodeName())), self, "addNewProperties")
        propertyNameSet = nextPackagePropertiesHashMap.keySet()
        propertyNameSetArray = propertyNameSet.toArray()
        size = len(propertyNameSetArray)
        for index in range(0, size):
            nextPropertyName = propertyNameSetArray[index]
            propertyValue = StringUtil.getInstance().getNonNull(nextPackagePropertiesHashMap.get(nextPropertyName))
            valueNode = DomSearchHelper.getNodeNoThrow(nextPropertyName, node.getChildNodes())
            if valueNode is not None:
                existingElementNodeTextNodeValue = DomNodeHelper.getTextNodeValue(valueNode)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                    self.logUtil.putF("\nIf property: \"" + (nextPropertyName if nextPropertyName is not None else "null") + " is the same as:\n" + "Node: " + (_js if [_js for _js in (node.getNodeName(),)][0] is not None else "null") + " then: " + (propertyValue if propertyValue is not None else "null") + "==" + (existingElementNodeTextNodeValue if existingElementNodeTextNodeValue is not None else "null"), self, "addNewProperties")
                if java_compare_to(propertyValue, existingElementNodeTextNodeValue) != 0:
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                        self.logUtil.putF("At least one Property from NameSpaceRequest Package was different from Node", self, "addNewProperties")
                    raise Exception("Property Modifications Should Not Occur")
            else:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                    self.logUtil.putF("Adding a new Property: " + (nextPropertyName if nextPropertyName is not None else "null") + "=" + (propertyValue if propertyValue is not None else "null"), self, "addNewProperties")
                newPropertyNode = ModDomHelper.createTextNode(document, nextPropertyName, propertyValue)
                node.appendChild(newPropertyNode)
        return node
    

    # throws Exception
    @java_hints(nextPackagePropertiesHashMap="HashMap", node="Node")
    def isElementValueTextNodeEqual(self, nextPackagePropertiesHashMap, node):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.data.tree.dom.DomData import DomData
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
            self.logUtil.putF("\nComparing the value property in: " + (_js if [_js for _js in (unicode(nextPackagePropertiesHashMap),)][0] is not None else "null") + "\nto node child leaves of node: " + (_js if [_js for _js in (node.getNodeName(),)][0] is not None else "null"), self, "isElementValueTextNodeEqual")
        propertyValue = nextPackagePropertiesHashMap.get(DomData.VALUE)
        valueNode = DomSearchHelper.getNodeNoThrow(DomData.VALUE, node.getChildNodes())
        if valueNode is not None:
            existingElementNodeTextNodeValue = DomNodeHelper.getTextNodeValue(valueNode)
            if java_compare_to(propertyValue, existingElementNodeTextNodeValue) == 0:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                    self.logUtil.putF("Value Node is the same", self, "isElementValueTextNodeEqual")
                return True
        else:
            return True
        return False
    

    # throws Exception
    @java_hints(nextPackagePropertiesHashMap="HashMap", elementNodeVector="BasicArrayList")
    def isElementValueTextNodeUnique(self, nextPackagePropertiesHashMap, elementNodeVector):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
            self.logUtil.putF("\nComparing Properties of: " + unicode(elementNodeVector.size()) + " Nodes", self, "isElementValueTextNodeUnique")
        size = elementNodeVector.size()
        for index in range(0, size):
            existingElementNode = elementNodeVector.get(index)
            if self.isElementValueTextNodeEqual(nextPackagePropertiesHashMap, existingElementNode):
                return index
        return -1
    

    # throws Exception
    @java_hints(document="Document", rootNode="Node", nameSpaceRequestParam="NameSpaceRequestParam")
    def addChildren(self, document, rootNode, nameSpaceRequestParam):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        node = rootNode
        packageVector = nameSpaceRequestParam.getPackages()
        size = packageVector.size()
        for index in range(1, size):
            nextPackageName = packageVector.get(index)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                self.logUtil.putF(unicode(StringMaker().append("\nTrying to Add Child to Node: ").append(node.getNodeName()).append("\nwith new PackageName: ").append(nextPackageName)), self, "addChildren")
            nextPackagePropertiesHashMap = nameSpaceRequestParam.getPackageProperties(index)
            elementNodeVector = DomSearchHelper.getAllNodesNoThrow(nextPackageName, node.getChildNodes())
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                self.logUtil.putF("\nDocument Contains " + unicode(elementNodeVector.size()) + " Node(s) With Same Name", self, "addChildren")
            isElementValueTextNodeUniqueIndex = self.isElementValueTextNodeUnique(nextPackagePropertiesHashMap, elementNodeVector)
            if (elementNodeVector.size() == 0 or isElementValueTextNodeUniqueIndex == -1) and not (nextPackageName.endswith(CommonSeps.getInstance().BRACKET_CLOSE)):
                nextNode = self.createPackageNode(document, nextPackageName, nextPackagePropertiesHashMap)
                node.appendChild(nextNode)
                node = nextNode
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                    self.logUtil.putF("\nAppended Package: " + (_js if [_js for _js in (node.getNodeName(),)][0] is not None else "null"), self, "addChildren")
                    self.logUtil.putF("\nAppended Document Created: " + (_js if [_js for _js in (XmlDocumentHelper.toString(document),)][0] is not None else "null"), self, "addChildren")
            elif nextPackageName.endswith(CommonSeps.getInstance().BRACKET_CLOSE):
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                    self.logUtil.putF("Package is MultiNode: just append", self, "addChildren")
                nextNode = self.createPackageMultiNode(document, nameSpaceRequestParam, nextPackageName, nextPackagePropertiesHashMap)
                node.appendChild(nextNode)
                node = nextNode
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                    self.logUtil.putF("\nAppended Multinode Element: " + (_js if [_js for _js in (XmlDocumentHelper.toString(document),)][0] is not None else "null"), self, "addChildren")
            else:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                    self.logUtil.putF("Value Node already exists: Now compare (properties to leaf nodes)", self, "addChildren")
                nodeNameDuplicateNode = elementNodeVector.get(isElementValueTextNodeUniqueIndex)
                node = self.addNewProperties(document, nodeNameDuplicateNode, nextPackagePropertiesHashMap)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                    self.logUtil.putF("\nDuplicate Node Found: Moving to next child ^", self, "addChildre")
        return document
    

    # throws Exception
    @java_hints(key="str", value="str", document="Document")
    def addNameSpace(self, key, value, document):
        from ab.org.allbinary.logic.communication.http.request.NameSpaceRequestParam import NameSpaceRequestParam
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
            self.logUtil.putF(unicode(StringMaker().append("NameSpace key: ").append(key).append(" Value: ").append(value)), self, "addNameSpace")
        nameSpaceRequestParam = NameSpaceRequestParam(key, value)
        packageVector = nameSpaceRequestParam.getPackages()
        size = packageVector.size()
        for index in range(0, size):
            packageName = packageVector.get(index)
            packagePropertiesHashMap = nameSpaceRequestParam.getPackageProperties(packageVector.indexOf(packageName))
            rootNode = self.getRootNode(packageName, packagePropertiesHashMap, document)
            if index < (_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
                return self.addChildren(document, rootNode, nameSpaceRequestParam)
        return document
    

    # throws Exception
    def toHashMap(self):
        from ab.org.allbinary.logic.communication.http.request.NameSpaceRequestParamData import NameSpaceRequestParamData
        from ab.org.allbinary.logic.communication.http.request.NameSpaceRequestParamData import NameSpaceRequestParamData
        from ab.org.allbinary.logic.communication.http.request.NameSpaceRequestParamData import NameSpaceRequestParamData
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.w3c.dom.Document import Document
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        document = DomDocumentHelper.create()
        hashMap = StdUtil.getInstance().createHashMap()
        keys = self.getMap().keySet()
        keyArray = keys.toArray()
        keySize = len(keyArray)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
            self.logUtil.putF("NameSpace Request Size: " + unicode(keys.size()), self, "toHashMap")
        for i in range(0, keySize):
            key = keyArray[i]
            anyType = self.getMap().get(key)
            className = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(anyType))
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                self.logUtil.putF("Request Param Class: " + (className if className is not None else "null"), self, "toHashMap")
            if isinstance(self.getMap().get(key), basestring):
                value = self.getMap().get(key)
                if key.find(NameSpaceRequestParamData.NAME) < 0:
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                        self.logUtil.putF("Not NameSpace key: " + (key if key is not None else "null") + " Value: " + (value if value is not None else "null"), self, "toHashMap()")
                    hashMap.put(java_new_string(key), java_new_string(value))
                else:
                    document = self.addNameSpace(java_new_string(key), java_new_string(value), document)
            elif (type(self.getMap().get(key)) is list):
                values = self.getMap().get(key)
                if key.find(NameSpaceRequestParamData.NAME) < 0:
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
                        self.logUtil.putF("Not NameSpace key: " + (key if key is not None else "null") + " Value: " + (values[0] if values[0] is not None else "null"), self, "toHashMap()")
                    hashMap.put(java_new_string(key), java_new_string(values[0]))
                else:
                    document = self.addNameSpace(java_new_string(key), java_new_string(values[0]), document)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().HTTPREQUEST):
            self.logUtil.putF("NameSpaceRequestParams: " + (_js if [_js for _js in (unicode(self.getMap()),)][0] is not None else "null") + "\ntoHashMap(): " + (_js if [_js for _js in (unicode(hashMap),)][0] is not None else "null") + "\nDocument Created: " + (_js if [_js for _js in (XmlDocumentHelper.toString(document),)][0] is not None else "null"), self, "toHashMap()")
        hashMap.put(NameSpaceRequestParamData.DOCUMENT, document)
        return hashMap
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.data.tree.dom.DomData import DomData
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


