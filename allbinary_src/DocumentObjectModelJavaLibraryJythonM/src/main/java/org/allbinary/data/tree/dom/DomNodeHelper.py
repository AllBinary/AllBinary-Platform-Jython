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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class DomNodeHelper(object):
    

    def __init__(self):
        pass
    

    @staticmethod
    @java_hints(parentNode="Node")
    def getFirstChildElement(parentNode):
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        node = parentNode.getFirstChild()
        if node is not None and node.getNodeType() != Node.ELEMENT_NODE:
            nodeList = parentNode.getChildNodes()
            for index in range(0, nodeList.getLength()):
                node = nodeList.item(index)
                if node.getNodeType() == 1:
                    break
        return node
    

    @staticmethod
    @java_hints(node="Node")
    def getTextNodeValue_j1(node):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.w3c.dom.Node import Node
        nodeTextNode = node.getFirstChild()
        if nodeTextNode is not None:
            return nodeTextNode.getNodeValue()
        else:
            return StringUtil.getInstance().EMPTY_STRING
    

    # throws Exception
    @staticmethod
    @java_hints(nodeName="str", nodeList="NodeList")
    def getTextNodeValue_j2(nodeName, nodeList):
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        node = DomSearchHelper.getNode(nodeName, nodeList)
        return DomNodeHelper.getTextNodeValue(node)

    @staticmethod
    def getTextNodeValue(*args):
        return getattr(DomNodeHelper, "getTextNodeValue_j" + unicode(len(args)))(*args)
    

    @staticmethod
    @java_hints(node="Node")
    def getTextNodesValue(node):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        stringBuffer = StringMaker()
        nodeList = node.getChildNodes()
        index = 0
        while index < nodeList.getLength():
            nodeTextNode = nodeList.item(index)
            if nodeTextNode.getNodeType() == Node.TEXT_NODE:
                if nodeTextNode is not None:
                    stringBuffer.append(nodeTextNode.getNodeValue())
            index += 1
        return unicode(stringBuffer)
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


