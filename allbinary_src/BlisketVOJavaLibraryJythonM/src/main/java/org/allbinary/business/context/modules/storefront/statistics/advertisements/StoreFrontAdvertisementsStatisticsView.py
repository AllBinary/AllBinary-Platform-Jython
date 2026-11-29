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
# package org.allbinary.business.context.modules.storefront.statistics.advertisements

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class StoreFrontAdvertisementsStatisticsView(DomNodeInterface):

    def _init_fields(self):
        if "storeFrontAdvertisementsStatisticsInterface" not in vars(self): self.storeFrontAdvertisementsStatisticsInterface = None
    

    def __init__(self, storeFrontAdvertisementsStatisticsInterface):
        StoreFrontAdvertisementsStatisticsView._init_fields(self)
        self.storeFrontAdvertisementsStatisticsInterface = storeFrontAdvertisementsStatisticsInterface
    

    # throws Exception
    def toXmlNode(self, document):
        from ab.org.allbinary.business.context.modules.storefront.statistics.advertisements.StoreFrontAdvertisementsStatisticsData import StoreFrontAdvertisementsStatisticsData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        hashMap = self.storeFrontAdvertisementsStatisticsInterface.toHashMap()
        node = ModDomHelper.createNameValueNodes(document, StoreFrontAdvertisementsStatisticsData.getInstance().NAME, hashMap)
        return node
# from java.util.HashMap import HashMap
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


