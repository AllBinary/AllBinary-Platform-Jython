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
# package org.allbinary.logic.visual.dhtml.style.css.property

from __future__ import absolute_import, division, print_function, unicode_literals



class CssPropertiesValidationFactory(object):
    

    def __init__(self):
        pass
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    def getInstance_j1_1(nodeList):
        from ab.org.allbinary.logic.visual.dhtml.style.css.property.CssPropertyData import CssPropertyData
        from ab.org.allbinary.logic.visual.dhtml.style.css.property.CssPropertyValidationFactory import CssPropertyValidationFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.control.validate.ValidationInterface import ValidationInterface
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        propertiesVector = BasicArrayListD()
        for index in range(0, nodeList.getLength()):
            node = nodeList.item(index)
            if node.getNodeName().compareTo(CssPropertyData.getInstance().NAME) == 0:
                cssPropertyValidationInterface = CssPropertyValidationFactory.getInstance(node)
                propertiesVector.add(cssPropertyValidationInterface)
        return propertiesVector
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    def getInstance_j1_2(hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        styles = BasicArrayListD()
        return styles

    @staticmethod
    def getInstance(*args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "NodeList" for base in type(args[0]).__mro__)):
            return CssPropertiesValidationFactory.getInstance_j1_1(*args)
        if len(args) == 1:
            return CssPropertiesValidationFactory.getInstance_j1_2(*args)
        return getattr(CssPropertiesValidationFactory, "getInstance_j" + unicode(len(args)))(*args)
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.control.validate.ValidationInterface import ValidationInterface
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


