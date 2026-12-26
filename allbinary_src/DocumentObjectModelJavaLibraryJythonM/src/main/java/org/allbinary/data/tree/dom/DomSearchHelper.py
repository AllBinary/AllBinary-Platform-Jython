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


class DomSearchHelper(object):
    

    def __init__(self):
        pass
    

    @staticmethod
    @java_hints(nodeName="str", nodeList="NodeList")
    def getNodeNoThrow(nodeName, nodeList):
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        numberOfNodes = nodeList.getLength()
        for index in range(0, numberOfNodes):
            node = nodeList.item(index)
            if java_compare_to(node.getNodeName(), nodeName) == 0:
                return node
        return None
    

    # throws Exception
    @staticmethod
    @java_hints(nodeName="str", nodeList="NodeList")
    def getNode(nodeName, nodeList):
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        node = DomSearchHelper.getNodeNoThrow(nodeName, nodeList)
        if node is not None:
            return node
        else:
            raise Exception((nodeName if nodeName is not None else "null") + " Node Not Found in search")
    

    # throws Exception
    @staticmethod
    @java_hints(nodeName="str", nodeList="NodeList")
    def getChildNodeList(nodeName, nodeList):
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        node = DomSearchHelper.getNode(nodeName, nodeList)
        return node.getChildNodes()
    

    # throws Exception
    @staticmethod
    @java_hints(nodeName="str", nodeList="NodeList")
    def getAllNodes(nodeName, nodeList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.w3c.dom.NodeList import NodeList
        vector = DomSearchHelper.getAllNodesNoThrow(nodeName, nodeList)
        if vector is None:
            raise Exception((nodeName if nodeName is not None else "null") + " Node Not Found in search")
        else:
            return vector
    

    @staticmethod
    @java_hints(nodeName="str", nodeList="NodeList")
    def getAllNodesNoThrow(nodeName, nodeList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        nodeVector = BasicArrayListD()
        numberOfNodes = nodeList.getLength()
        for index in range(0, numberOfNodes):
            node = nodeList.item(index)
            if java_compare_to(node.getNodeName(), nodeName) == 0:
                nodeVector.add(node)
        return nodeVector
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


