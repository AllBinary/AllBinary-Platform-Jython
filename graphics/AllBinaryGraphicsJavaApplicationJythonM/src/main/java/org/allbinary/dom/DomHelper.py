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
# package org.allbinary.dom

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class DomHelper(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return DomHelper.instance
    

    def __init__(self):
        DomHelper._init_fields(self)
    

    def createDocument_j0(self):
        from ab.org.w3c.dom.Document import Document
        try:
            factory = DocumentBuilderFactory.newInstance()
            builder = factory.newDocumentBuilder()
            document = builder.newDocument()
            return document
        except Exception as e:
            return None
    

    # throws Exception
    @java_hints(xmlFile="File")
    def createDocument_j1(self, xmlFile):
        from ab.java.io.File import File
        from ab.org.w3c.dom.Document import Document
        try:
            factory = DocumentBuilderFactory.newInstance()
            builder = factory.newDocumentBuilder()
            document = builder.parse(xmlFile)
            return document
        except Exception as e:
            raise e

    def createDocument(self, *args):
        implementation = DomHelper.__dict__.get("createDocument_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, DomHelper)(*args)
        return super(DomHelper, self).createDocument(*args)
    

    # throws Exception
    @java_hints(document="Document")
    def toString(self, document):
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        from ab.org.w3c.dom.Document import Document
        try:
            domSource = DOMSource(document)
            byteArrayOutputStream = ByteArrayOutputStream()
            streamResult = StreamResult(byteArrayOutputStream)
            copyTransformerFactory = TransformerFactory.newInstance()
            copyTransformer = copyTransformerFactory.newTransformer()
            copyTransformer.transform(domSource, streamResult)
            return unicode(byteArrayOutputStream)
        except Exception as e:
            raise e
    

    # throws Exception
    @java_hints(file="File", document="Document")
    def save(self, file, document):
        from ab.java.io.File import File
        from ab.org.w3c.dom.Document import Document
        try:
            copyTransformerFactory = TransformerFactory.newInstance()
            copyTransformer = copyTransformerFactory.newTransformer()
            domSource = DOMSource(document)
            file.createNewFile()
            streamResult = StreamResult(file)
            copyTransformer.transform(domSource, streamResult)
        except Exception as e:
            raise e
    

    # throws Exception
    @java_hints(nodeName="str", nodeList="NodeList")
    def getChildNodeList(self, nodeName, nodeList):
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        numberOfNodes = nodeList.getLength()
        for index in range(0, numberOfNodes):
            node = nodeList.item(index)
            if java_compare_to(node.getNodeName(), nodeName) == 0:
                return node.getChildNodes()
        raise Exception((nodeName if nodeName is not None else "null") + " Node Not Found")
    

    # throws Exception
    @java_hints(nodeName="str", nodeList="NodeList")
    def getChildrenWithoutTextNodes(self, nodeName, nodeList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        list_ = BasicArrayListD()
        childNodeList = self.getChildNodeList(nodeName, nodeList)
        numberOfChildren = childNodeList.getLength()
        for index in range(0, numberOfChildren):
            node = childNodeList.item(index)
            if node.getNodeType() != Node.TEXT_NODE:
                list_.add(node)
        return list_
    

    # throws Exception
    @java_hints(nodeList="NodeList")
    def getWithoutTextNodes(self, nodeList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        list_ = BasicArrayListD()
        numberOfChildren = nodeList.getLength()
        for index in range(0, numberOfChildren):
            node = nodeList.item(index)
            if node.getNodeType() != Node.TEXT_NODE:
                list_.add(node)
        return list_
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(nodeName="str", nodeList="NodeList")
    def searchNodeList_j2_1(self, nodeName, nodeList):
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        numberOfNodes = nodeList.getLength()
        for index in range(0, numberOfNodes):
            node = nodeList.item(index)
            self.logUtil.putF("NodeName: " + (_js if [_js for _js in (node.getNodeName(),)][0] is not None else "null"), self, "searchNodeList")
            if java_compare_to(node.getNodeName(), nodeName) == 0:
                return node
        raise Exception((nodeName if nodeName is not None else "null") + " Node Not Found in search")
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(nodeName="str", nodeList="BasicArrayList")
    def searchNodeList_j2_2(self, nodeName, nodeList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.w3c.dom.Node import Node
        numberOfNodes = nodeList.size()
        for index in range(0, numberOfNodes):
            node = nodeList.get(index)
            self.logUtil.putF("NodeName: " + (_js if [_js for _js in (node.getNodeName(),)][0] is not None else "null"), self, "searchNodeList")
            if java_compare_to(node.getNodeName(), nodeName) == 0:
                return node
        raise Exception((nodeName if nodeName is not None else "null") + " Node Not Found in search")

    def searchNodeList(self, *args):
        if len(args) == 2 and True and (args[0] is None or isinstance(args[0], basestring)) and (args[1] is None or any(base.__name__ == "NodeList" for base in type(args[1]).__mro__)):
            return DomHelper.__dict__["searchNodeList_j2_1"].__get__(self, DomHelper)(*args)
        if len(args) == 2:
            return DomHelper.__dict__["searchNodeList_j2_2"].__get__(self, DomHelper)(*args)
        implementation = DomHelper.__dict__.get("searchNodeList_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, DomHelper)(*args)
        return super(DomHelper, self).searchNodeList(*args)
# from java.io.ByteArrayOutputStream import ByteArrayOutputStream
# from java.io.File import File
# from javax.xml.parsers.DocumentBuilder import DocumentBuilder
# from javax.xml.parsers.DocumentBuilderFactory import DocumentBuilderFactory
# from javax.xml.transform.Transformer import Transformer
# from javax.xml.transform.TransformerFactory import TransformerFactory
# from javax.xml.transform.dom.DOMSource import DOMSource
# from javax.xml.transform.stream.StreamResult import StreamResult
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


def _DomHelper_instance():
    return DomHelper()

lazy_static(DomHelper, "instance", _DomHelper_instance)

