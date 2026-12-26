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
# package org.allbinary.data.tables.user.commerce.inventory.order

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.communication.sql.AbSqlBean import AbSqlBean
from ab.org.allbinary.data.tables.user.commerce.inventory.order.OrderItemsEntityInterface import OrderItemsEntityInterface


@java_inherited_overloads
class OrderItemsEntity(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AbSqlBean, OrderItemsEntityInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("basicItemData", None)
        vars(self).setdefault("tableName", None)

    def _init_fields(self):
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.basicItemData = BasicItemData.getInstance()
        self.tableName = "orderitems"
    

    def __init__(self):
        OrderItemsEntity._java_defaults(self)
        from ab.org.allbinary.business.init.db.HistoryDbInitInfo import HistoryDbInitInfo
        super(OrderItemsEntity, self).__init__(HistoryDbInitInfo())
        OrderItemsEntity._init_fields(self)
        self.setTableName(self.tableName)
    

    @java_hints(userName="str", order="OrderInterface")
    def insert_j2(self, userName, order):
        from ab.java.util.Set import Set
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface
        from ab.org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderInterface import OrderInterface
        from ab.org.allbinary.data.generator.OrderItemIdGenerator import OrderItemIdGenerator
        from ab.org.allbinary.data.tables.TableDataFactory import TableDataFactory
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntity import InventoryEntity
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        vector = BasicArrayListD()
        try:
            basket = order.getBasket()
            items = basket.getIds()
            ZERO_STRING = TableDataFactory.getInstance().ZERO_STRING
            EMPTY_STRING = StringUtil.getInstance().EMPTY_STRING
            inventoryEntity = InventoryEntityFactory.getInstance().getInventoryEntityInstance()
            itemsArray = items.toArray()
            itemsSize = len(itemsArray)
            for i in range(0, itemsSize):
                item = itemsArray[i]
                itemInterface = inventoryEntity.getItem(item)
                vector = BasicArrayListD()
                vector.add(OrderItemIdGenerator().getNext())
                vector.add(order.getId())
                vector.add(TableDataFactory.getInstance().INTEGER_MAX_VALUE_STRING)
                vector.add(userName)
                vector.add(order.getStoreName())
                vector.add(itemInterface.getId())
                vector.add(unicode(basket.getNumberOf(item)))
                vector.add(itemInterface.getNewOrUsed())
                vector.add(itemInterface.getSummary())
                vector.add(itemInterface.getDistributor())
                vector.add(itemInterface.getIdUsedByDistributor())
                vector.add(itemInterface.getProducedBy())
                vector.add(itemInterface.getProductionDate())
                vector.add(itemInterface.getStartProductionDate())
                vector.add(itemInterface.getDescription())
                vector.add(itemInterface.getKeywords())
                vector.add(itemInterface.getCategory())
                vector.add(itemInterface.getType())
                vector.add(itemInterface.getSmallImage())
                vector.add(itemInterface.getMediumImage())
                vector.add(itemInterface.getLargeImage())
                vector.add(itemInterface.getWeight())
                vector.add(unicode(itemInterface.getPrice()))
                vector.add(itemInterface.getComment())
                vector.add(itemInterface.getCustoms())
                vector.add(itemInterface.getDownloads())
                vector.add(EMPTY_STRING)
                vector.add(EMPTY_STRING)
                vector.add(EMPTY_STRING)
                vector.add(EMPTY_STRING)
                vector.add(EMPTY_STRING)
                vector.add(EMPTY_STRING)
                vector.add(EMPTY_STRING)
                vector.add(EMPTY_STRING)
                vector.add(EMPTY_STRING)
                vector.add(EMPTY_STRING)
                vector.add(EMPTY_STRING)
                vector.add(EMPTY_STRING)
                vector.add(EMPTY_STRING)
                vector.add(ZERO_STRING)
                vector.add(ZERO_STRING)
                vector.add(ZERO_STRING)
                vector.add(ZERO_STRING)
                self.insert(vector)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF("Command Success Added: " + unicode(items.size()), self, self.INSERT)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put("Command Failed: " + (_js if [_js for _js in (unicode(vector),)][0] is not None else "null"), self, self.INSERT, e)
    

    @java_hints(orderId="str", groupId="str", status="str")
    def setStatus(self, orderId, groupId, status):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.shipping.ShippingMethodData import ShippingMethodData
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            whereHashMap = StdUtil.getInstance().createHashMap()
            updateHashMap = StdUtil.getInstance().createHashMap()
            whereHashMap.put(OrderData.ID, orderId)
            whereHashMap.put(ShippingMethodData.GROUP, groupId)
            updateHashMap.put(OrderHistoryData.STATUS, status)
            java_super_call(super(OrderItemsEntity, self), "updateWhere", whereHashMap, updateHashMap)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "setStatus", e)
    

    @java_hints(orderId="str")
    def isEverythingShipped(self, orderId):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            itemStatusVector = java_super_call(super(OrderItemsEntity, self), "getColumnWhere", OrderHistoryData.STATUS, OrderData.ID, orderId)
            size = itemStatusVector.size()
            for index in range(0, size):
                status = itemStatusVector.get(index)
                if java_compare_to(status, OrderHistoryData.SHIPPED) != 0:
                    return False
            return True
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "isEverythingShipped", e)
            return False
    

    @java_hints(orderId="str")
    def getBasketReview(self, orderId):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.business.user.commerce.inventory.basket.BasketReview import BasketReview
        from ab.org.allbinary.business.user.commerce.inventory.item.Item import Item
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            basketReview = BasketReview()
            keyValues = StdUtil.getInstance().createHashMap()
            keyValues.put(OrderData.ID, orderId)
            items = java_super_call(super(OrderItemsEntity, self), "getRows", keyValues)
            entryData = EntryData.getInstance()
            if items is not None and items.size() > 0:
                EMPTY_STRING = StringUtil.getInstance().EMPTY_STRING
                itemsArray = items.toArray()
                itemsSize = len(itemsArray)
                for i in range(0, itemsSize):
                    itemHashMap = itemsArray[i]
                    itemHashMap.put(self.basicItemData.INBASKETS, EMPTY_STRING)
                    itemHashMap.put(entryData.ENABLE, EMPTY_STRING)
                    itemHashMap.put(entryData.TIMECREATED, EMPTY_STRING)
                    itemHashMap.put(entryData.LASTMODIFIED, EMPTY_STRING)
                    itemHashMap.put(self.basicItemData.GROUPS, EMPTY_STRING)
                    itemHashMap.put(self.basicItemData.OPTIONS, EMPTY_STRING)
                    itemHashMap.put(self.basicItemData.PERMISSIONS, EMPTY_STRING)
                    itemHashMap.put(self.basicItemData.SPECIALS, EMPTY_STRING)
                    item = Item(itemHashMap)
                    basketReview.addItem(item)
                return basketReview
            else:
                return None
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "getBasketReview", e)
            return None
    

    def createTableStatement(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.address.ShippingAddressData import ShippingAddressData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.shipping.ShippingMethodData import ShippingMethodData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        entryData = EntryData.getInstance()
        stringBuffer = StringMaker()
        stringBuffer.append("CREATE TABLE ")
        stringBuffer.append(self.tableName)
        stringBuffer.append(" (")
        stringBuffer.append(entryData.ID)
        stringBuffer.append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL)
        stringBuffer.append(OrderData.ID)
        stringBuffer.append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL)
        stringBuffer.append(ShippingMethodData.GROUP)
        stringBuffer.append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL)
        stringBuffer.append(UserData.USERNAME)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(StoreFrontData.getInstance().NAME)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(self.basicItemData.ID)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(self.basicItemData.NUMBER)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(self.basicItemData.NEWORUSED)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(self.basicItemData.SUMMARY)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(self.basicItemData.DISTRIBUTOR)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(self.basicItemData.IDUSEDBYDISTRIBUTOR)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(self.basicItemData.PRODUCEDBY)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(self.basicItemData.PRODUCTIONDATE)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(self.basicItemData.STARTPRODUCTIONDATE)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(self.basicItemData.DESCRIPTION)
        stringBuffer.append(self.sqlTypeStrings.BLOB_NOT_NULL)
        stringBuffer.append(self.basicItemData.KEYWORDS)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(self.basicItemData.CATEGORY)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(self.basicItemData.TYPE)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(self.basicItemData.SMALLIMAGE)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(self.basicItemData.MEDIUMIMAGE)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(self.basicItemData.LARGEIMAGE)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(self.basicItemData.WEIGHT)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(self.basicItemData.PRICE)
        stringBuffer.append(" VARCHAR(20) NOT NULL,")
        stringBuffer.append(self.basicItemData.COMMENT)
        stringBuffer.append(self.sqlTypeStrings.BLOB_NOT_NULL)
        stringBuffer.append(self.basicItemData.CUSTOMS)
        stringBuffer.append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL)
        stringBuffer.append(self.basicItemData.DOWNLOADS)
        stringBuffer.append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL)
        stringBuffer.append(ShippingMethodData.COST)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(OrderHistoryData.TAX)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(ShippingAddressData.NAME)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(ShippingAddressData.STREET)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(ShippingAddressData.CITY)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(ShippingAddressData.STATE)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(ShippingAddressData.CODE)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(ShippingAddressData.COUNTRY)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(ShippingMethodData.NAME)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(entryData.SPECIAL)
        stringBuffer.append(" VARCHAR(255) ,")
        stringBuffer.append(OrderHistoryData.STATUS)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(OrderHistoryData.CANCELINFO)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(OrderHistoryData.CANCELTYPE)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(OrderHistoryData.SHIPPEDDATE)
        stringBuffer.append(" BIGINT(19) UNSIGNED ,")
        stringBuffer.append(OrderHistoryData.ORDERDATE)
        stringBuffer.append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL)
        stringBuffer.append(OrderHistoryData.TRANSDATE)
        stringBuffer.append(" BIGINT(19) UNSIGNED ,")
        stringBuffer.append(OrderHistoryData.CANCELDATE)
        stringBuffer.append(" BIGINT(19) UNSIGNED ,")
        stringBuffer.append("PRIMARY KEY(")
        stringBuffer.append(entryData.ID)
        stringBuffer.append(") )")
        return unicode(stringBuffer)
    

    def createTable(self):
        return java_super_call(super(OrderItemsEntity, self), "createTable", self.createTableStatement())
    

    def dropTable(self):
        return java_super_call(super(OrderItemsEntity, self), "dropTable")
    

    @java_hints(values="BasicArrayList")
    def insert_j1(self, values):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        java_super_call(super(OrderItemsEntity, self), "insert", values)

    def insert(self, *args):
        implementation = OrderItemsEntity.__dict__.get("insert_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, OrderItemsEntity)(*args)
        return super(OrderItemsEntity, self).insert(*args)
# from java.util.HashMap import HashMap
# from java.util.ListIterator import ListIterator
# from java.util.Set import Set
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.init.db.HistoryDbInitInfo import HistoryDbInitInfo
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.business.user.UserData import UserData
# from org.allbinary.business.user.address.ShippingAddressData import ShippingAddressData
# from org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface
# from org.allbinary.business.user.commerce.inventory.basket.BasketReview import BasketReview
# from org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
# from org.allbinary.business.user.commerce.inventory.item.Item import Item
# from org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface
# from org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
# from org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
# from org.allbinary.business.user.commerce.inventory.order.OrderInterface import OrderInterface
# from org.allbinary.business.user.commerce.shipping.ShippingMethodData import ShippingMethodData
# from org.allbinary.data.generator.OrderItemIdGenerator import OrderItemIdGenerator
# from org.allbinary.data.tables.TableDataFactory import TableDataFactory
# from org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntity import InventoryEntity
# from org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


