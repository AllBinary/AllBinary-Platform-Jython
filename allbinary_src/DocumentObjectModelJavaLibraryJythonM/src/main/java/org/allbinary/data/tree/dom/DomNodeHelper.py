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



class DomNodeHelper(object):
    

    def __init__(self):
        pass
    

    @staticmethod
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
    def getTextNodesValue(node):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        stringBuffer = StringMaker()
        nodeList = node.getChildNodes()
        for index in range(0, nodeList.getLength()):
            nodeTextNode = nodeList.item(index)
            if nodeTextNode.getNodeType() == Node.TEXT_NODE:
                if nodeTextNode is not None:
                    stringBuffer.append(nodeTextNode.getNodeValue())
        return unicode(stringBuffer)
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


