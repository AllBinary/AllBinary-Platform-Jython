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
# package org.allbinary.business.context.modules.storefront.statistics.inventory

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class StoreFrontInventoryStatisticsView(DomNodeInterface):

    def _init_fields(self):
        if "storeFrontInventoryStatisticsInterface" not in vars(self): self.storeFrontInventoryStatisticsInterface = None
    

    @java_hints(storeFrontInventoryStatisticsInterface="StoreFrontInventoryStatisticsInterface")
    def __init__(self, storeFrontInventoryStatisticsInterface):
        StoreFrontInventoryStatisticsView._init_fields(self)
        self.storeFrontInventoryStatisticsInterface = storeFrontInventoryStatisticsInterface
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.business.context.modules.storefront.statistics.inventory.StoreFrontInventoryStatisticsData import StoreFrontInventoryStatisticsData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        hashMap = self.storeFrontInventoryStatisticsInterface.toHashMap()
        node = getattr(ModDomHelper, "createNameValueNodes_j3_2", ModDomHelper.createNameValueNodes)(document, StoreFrontInventoryStatisticsData.getInstance().NAME, hashMap)
        return node
# from java.util.HashMap import HashMap
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


