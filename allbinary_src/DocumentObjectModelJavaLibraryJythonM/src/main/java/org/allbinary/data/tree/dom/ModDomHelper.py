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
# package org.allbinary.data.tree.dom

from __future__ import absolute_import, division, print_function, unicode_literals



class ModDomHelper(object):
    

    def __init__(self):
        pass
    

    # throws Exception
    @staticmethod
    def createTextNode(document, name, text):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        newValueNode = document.createElement(name)
        newValueTextNode = document.createTextNode(text)
        newValueNode.appendChild(newValueTextNode)
        return newValueNode
    

    # throws Exception
    @staticmethod
    def createValueNode(document, text):
        from ab.org.allbinary.data.tree.dom.DomData import DomData
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return ModDomHelper.createTextNode(document, DomData.VALUE, text)
    

    # throws Exception
    @staticmethod
    def createNameNode(document, text):
        from ab.org.allbinary.data.tree.dom.DomData import DomData
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return ModDomHelper.createTextNode(document, DomData.NAME, text)
    

    # throws Exception
    @staticmethod
    def createIndexNode(document, index):
        from ab.org.allbinary.data.tree.dom.DomData import DomData
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return ModDomHelper.createTextNode(document, DomData.INDEX, unicode(int(index)))
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    def createNameValueNodes_j4_1(document, elementName, nameText, valueText):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        newNode = document.createElement(elementName)
        newNode.appendChild(ModDomHelper.createNameNode(document, nameText))
        newNode.appendChild(ModDomHelper.createValueNode(document, valueText))
        return newNode
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    def createNameValueNodes_j3_1(document, elementNameAndNameText, valueText):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        newNode = ModDomHelper.createNameValueNodes(document, elementNameAndNameText, elementNameAndNameText, valueText)
        return newNode
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    def createNameValueIndexNodes_j4_1(document, elementNameAndNameText, index, valueText):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        newNode = ModDomHelper.createNameValueNodes(document, elementNameAndNameText, valueText)
        newNode.appendChild(ModDomHelper.createIndexNode(document, index))
        return newNode
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    def createNameValueNodes_j3_2(document, rootNode, hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = document.createElement(rootNode)
        return ModDomHelper.createNameValueNodes(document, node, hashMap)
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    def createNameValueNodes_j3_3(document, node, hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.logic.java.anyType.clazz.ClassUtil import ClassUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        stringUtil = StringUtil.getInstance()
        keySet = hashMap.keySet()
        keyArray = keySet.toArray()
        size = len(keyArray)
        for i in range(0, size):
            objectKey = keyArray[i]
            name = objectKey
            anyType = hashMap.get(objectKey)
            if anyType is None:
                value = stringUtil.EMPTY_STRING
                node.appendChild(ModDomHelper.createNameValueNodes(document, name, value))
            elif isinstance(anyType, basestring):
                value = stringUtil.getNonNull(anyType)
                node.appendChild(ModDomHelper.createNameValueNodes(document, name, value))
            elif isinstance(anyType, HashMap):
                node.appendChild(ModDomHelper.createNameValueNodes(document, name, hashMap))
            else:
                raise Exception("HashMap value is the wrong instance and is: " + unicode(ClassUtil.viewAll(anyType, CommonSeps.getInstance().NEW_LINE)))
        return node
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    def createNameValueNodes_j4_2(document, rootNodeName, duplicateNodeName, valueVector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        stringUtil = StringUtil.getInstance()
        node = document.createElement(rootNodeName)
        size = valueVector.size()
        for i in range(0, size):
            value = stringUtil.getNonNull(valueVector.get(i))
            node.appendChild(ModDomHelper.createNameValueNodes(document, duplicateNodeName, value))
        return node

    @staticmethod
    def createNameValueNodes(*args):
        if len(args) == 4 and True and (args[0] is None or any(base.__name__ == "Document" for base in type(args[0]).__mro__)) and (args[1] is None or isinstance(args[1], basestring)) and (args[2] is None or isinstance(args[2], basestring)) and (args[3] is None or isinstance(args[3], basestring)):
            return ModDomHelper.createNameValueNodes_j4_1(*args)
        if len(args) == 3 and True and (args[0] is None or any(base.__name__ == "Document" for base in type(args[0]).__mro__)) and (args[1] is None or isinstance(args[1], basestring)) and (args[2] is None or isinstance(args[2], basestring)):
            return ModDomHelper.createNameValueNodes_j3_1(*args)
        if len(args) == 3 and True and (args[0] is None or any(base.__name__ == "Document" for base in type(args[0]).__mro__)) and (args[1] is None or isinstance(args[1], basestring)) and not isinstance(args[2], (basestring, list, int, long, float)):
            return ModDomHelper.createNameValueNodes_j3_2(*args)
        if len(args) == 3:
            return ModDomHelper.createNameValueNodes_j3_3(*args)
        if len(args) == 4:
            return ModDomHelper.createNameValueNodes_j4_2(*args)
        return getattr(ModDomHelper, "createNameValueNodes_j" + unicode(len(args)))(*args)
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    def createNameValueIndexNodes_j4_2(document, rootNodeName, duplicateNodeName, valueVector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        stringUtil = StringUtil.getInstance()
        node = document.createElement(rootNodeName)
        size = valueVector.size()
        for index in range(0, size):
            value = stringUtil.getNonNull(valueVector.get(index))
            node.appendChild(ModDomHelper.createNameValueIndexNodes(document, duplicateNodeName, index, value))
        return node

    @staticmethod
    def createNameValueIndexNodes(*args):
        if len(args) == 4 and True and (args[0] is None or any(base.__name__ == "Document" for base in type(args[0]).__mro__)) and (args[1] is None or isinstance(args[1], basestring)) and isinstance(args[2], (int, long)) and not isinstance(args[2], bool) and (args[3] is None or isinstance(args[3], basestring)):
            return ModDomHelper.createNameValueIndexNodes_j4_1(*args)
        if len(args) == 4:
            return ModDomHelper.createNameValueIndexNodes_j4_2(*args)
        return getattr(ModDomHelper, "createNameValueIndexNodes_j" + unicode(len(args)))(*args)
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    def createNodeWithValueNodes_j3_1(document, rootNode, hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = document.createElement(rootNode)
        return ModDomHelper.createNodeWithValueNodes(document, node, hashMap)
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    def createNodeWithValueNodes_j3_2(document, node, hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        stringUtil = StringUtil.getInstance()
        keySet = hashMap.keySet()
        keyArray = keySet.toArray()
        size = len(keyArray)
        for i in range(0, size):
            name = keyArray[i]
            anyType = hashMap.get(name)
            value = stringUtil.getNonNull(anyType)
            node.appendChild(ModDomHelper.createTextNode(document, name, value))
        return node

    @staticmethod
    def createNodeWithValueNodes(*args):
        if len(args) == 3 and True and (args[0] is None or any(base.__name__ == "Document" for base in type(args[0]).__mro__)) and (args[1] is None or isinstance(args[1], basestring)) and not isinstance(args[2], (basestring, list, int, long, float)):
            return ModDomHelper.createNodeWithValueNodes_j3_1(*args)
        if len(args) == 3:
            return ModDomHelper.createNodeWithValueNodes_j3_2(*args)
        return getattr(ModDomHelper, "createNodeWithValueNodes_j" + unicode(len(args)))(*args)
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.java.anyType.clazz.ClassUtil import ClassUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


