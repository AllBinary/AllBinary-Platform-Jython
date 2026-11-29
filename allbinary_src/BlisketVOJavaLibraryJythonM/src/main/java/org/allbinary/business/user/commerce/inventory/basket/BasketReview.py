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
# package org.allbinary.business.user.commerce.inventory.basket

from __future__ import absolute_import, division, print_function, unicode_literals



class BasketReview(object):

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.items = BasicArrayListD()
    

    def __init__(self):
        BasketReview._init_fields(self)
    

    def isValid(self):
        return True
    

    def addItem(self, item):
        from ab.org.allbinary.business.user.commerce.inventory.item.Item import Item
        self.items.add(item)
    

    def getItems(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.items
    

    def removeItem(self, id):
        from ab.org.allbinary.business.user.commerce.inventory.item.Item import Item
        itemArray = self.items.toArray()
        size = len(itemArray)
        for index in range(0, size):
            item = itemArray[index]
            if item.getId().compareTo(id) == 0:
                self.items.remove(item)
    

    def adjustItem(self, id, num):
        from ab.org.allbinary.business.user.commerce.inventory.item.Item import Item
        itemArray = self.items.toArray()
        size = len(itemArray)
        for index in range(0, size):
            item = itemArray[index]
            if item.getId().compareTo(id) == 0:
                item.setNumber(num)
    

    def getTotalWeight(self):
        from ab.org.allbinary.business.user.commerce.inventory.item.Item import Item
        weightFloat = 0.0
        itemArray = self.items.toArray()
        size = len(itemArray)
        for index in range(0, size):
            item = itemArray[index]
            weightFloat += float(float(item.getWeight()))
        return unicode(float(weightFloat))
    

    def getNumberOfItems(self):
        return int(self.items.size())
    

    def getIds(self):
        from ab.java.util.HashSet import HashSet
        from ab.java.util.Set import Set
        from ab.org.allbinary.business.user.commerce.inventory.item.Item import Item
        idSet = HashSet()
        itemArray = self.items.toArray()
        size = len(itemArray)
        for index in range(0, size):
            item = itemArray[index]
            idSet.add(item.getId())
        return idSet
    

    def getNumberOf(self, id):
        from ab.org.allbinary.business.user.commerce.inventory.item.Item import Item
        itemArray = self.items.toArray()
        size = len(itemArray)
        for index in range(0, size):
            item = itemArray[index]
            if item.getId().compareTo(id) == 0:
                return int(item.getNumber())
        return int(0)
    

    # throws Exception
    def toXmlNode(self, document):
        from ab.org.allbinary.business.user.commerce.inventory.basket.BasketData import BasketData
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.user.commerce.inventory.item.Item import Item
        from ab.org.allbinary.business.user.commerce.inventory.item.ItemView import ItemView
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = document.createElement(BasketData.BASKET)
        itemArray = self.items.toArray()
        size = len(itemArray)
        for index in range(0, size):
            item = itemArray[index]
            node.appendChild(ItemView(item, BasicArrayListD()).toXmlNode(document))
        return node
# from java.util.HashSet import HashSet
# from java.util.Set import Set
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.user.commerce.inventory.item.Item import Item
# from org.allbinary.business.user.commerce.inventory.item.ItemView import ItemView
# from org.allbinary.logic.StdUtil import StdUtil
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


