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
# package org.allbinary.business.category

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class CategoryView(DomNodeInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "categoryInterface" not in vars(self): self.categoryInterface = None
    

    @java_hints(categoryInterface="CategoryInterface")
    def __init__(self, categoryInterface):
        CategoryView._init_fields(self)
        self.categoryInterface = categoryInterface
    

    def getCategoryInterface(self):
        return self.categoryInterface
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface
        from ab.org.allbinary.business.category.properties.CategoryPropertiesView import CategoryPropertiesView
        from ab.org.allbinary.logic.java.anyType.InterfaceUtil import InterfaceUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        node = document.createElement(CategoryData.getInstance().NAME)
        childCategoryVector = self.categoryInterface.getChildNodes()
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
            self.logUtil.putF("Number Of Children: " + unicode(childCategoryVector.size()), self, "toXmlNode")
        size = childCategoryVector.size()
        for i in range(0, size):
            anyType = childCategoryVector.get(i)
            categoryPropertiesInterface = None
            if InterfaceUtil.isImplemented("CategoryPropertiesInterface", anyType):
                categoryPropertiesInterface = anyType
            elif InterfaceUtil.isImplemented("CategoryInterface", anyType):
                categoryInterface = anyType
                categoryPropertiesInterface = categoryInterface.getProperties()
            else:
                isImpl = InterfaceUtil.viewAll(type(anyType), CommonSeps.getInstance().NEW_LINE)
                raise Exception("CategoryView found unknown object.\n" + "Show Testing:" + (isImpl if isImpl is not None else "null"))
            childCategoryNode = CategoryPropertiesView(categoryPropertiesInterface).toXmlNode(document)
            node.appendChild(childCategoryNode)
        return node
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface
# from org.allbinary.business.category.properties.CategoryPropertiesView import CategoryPropertiesView
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.java.anyType.InterfaceUtil import InterfaceUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


