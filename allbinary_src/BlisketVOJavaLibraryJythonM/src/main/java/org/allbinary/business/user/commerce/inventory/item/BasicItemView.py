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
# package org.allbinary.business.user.commerce.inventory.item

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class BasicItemView(DomNodeInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.basicItemData = BasicItemData.getInstance()
        if "itemInterface" not in vars(self): self.itemInterface = None
        if "vector" not in vars(self): self.vector = None
    

    @java_hints(itemInterface="ItemInterface", vector="BasicArrayList")
    def __init__(self, itemInterface, vector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        BasicItemView._init_fields(self)
        self.itemInterface = itemInterface
        self.vector = vector
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRODUCTSEARCHLOGGING):
            self.logUtil.putF(self.commonStrings.START, self, "toXmlNode")
        hashMap = self.itemInterface.toHashMap()
        EMPTY_STRING = StringUtil.getInstance().EMPTY_STRING
        hashMap.put(self.basicItemData.IMAGE, EMPTY_STRING)
        stringUtil = StringUtil.getInstance()
        keySet = hashMap.keySet()
        node = document.createElement(self.basicItemData.ITEM)
        nameArray = keySet.toArray()
        size2 = len(nameArray)
        for index in range(0, size2):
            name = nameArray[index]
            value = hashMap.get(name)
            value = stringUtil.getNonNull(value)
            node.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, name, value))
        totalNode = getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, self.basicItemData.TOTAL, unicode(self.itemInterface.getTotal()))
        node.appendChild(totalNode)
        size = self.vector.size()
        for index in range(0, size):
            domNodeInterface = self.vector.get(index)
            customNode = domNodeInterface.toXmlNode(document)
            node.appendChild(customNode)
        return node
    

    def toXmlDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    def view(self):
        return None
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData


