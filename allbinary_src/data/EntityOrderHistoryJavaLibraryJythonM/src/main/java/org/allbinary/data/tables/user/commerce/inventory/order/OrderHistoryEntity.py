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

import random
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import datetime
from ab.java.util.Calendar import Calendar
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.communication.sql.AbSqlBean import AbSqlBean
from ab.org.allbinary.data.tables.user.commerce.inventory.order.OrderHistoryEntityInterface import OrderHistoryEntityInterface


@java_inherited_overloads
class OrderHistoryEntity(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AbSqlBean, OrderHistoryEntityInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("tableName", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.tableName = "orderhistory"
    

    def __init__(self):
        OrderHistoryEntity._java_defaults(self)
        from ab.org.allbinary.business.init.db.HistoryDbInitInfo import HistoryDbInitInfo
        super(OrderHistoryEntity, self).__init__(HistoryDbInitInfo())
        OrderHistoryEntity._init_fields(self)
        self.setTableName(self.tableName)
    

    @java_hints(userName="str", order="Order")
    def insert_j2(self, userName, order):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        from ab.org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface
        from ab.org.allbinary.business.user.commerce.inventory.order.Order import Order
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentInterface import PaymentInterface
        from ab.org.allbinary.business.user.commerce.money.tax.TaxFactory import TaxFactory
        from ab.org.allbinary.business.user.commerce.shipping.ShippingMethods import ShippingMethods
        from ab.org.allbinary.business.user.commerce.shipping.modules.ShippingInterface import ShippingInterface
        from ab.org.allbinary.data.generator.OrderHistoryIdGenerator import OrderHistoryIdGenerator
        from ab.org.allbinary.data.tables.TableDataFactory import TableDataFactory
        from ab.org.allbinary.data.tables.user.address.billing.BillingAddressesEntity import BillingAddressesEntity
        from ab.org.allbinary.data.tables.user.address.shipping.ShippingAddressesEntity import ShippingAddressesEntity
        from ab.org.allbinary.data.tables.user.commerce.money.payment.PaymentEntity import PaymentEntity
        from ab.org.allbinary.logic.control.crypt.SuperCrypt import SuperCrypt
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.system.security.licensing.ServiceClientInformationInterfaceFactory import ServiceClientInformationInterfaceFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        vector = BasicArrayListD()
        try:
            paymentInterface = PaymentEntity().getDefault(userName)
            billingAddress = BillingAddressesEntity(userName).getDefault()
            shippingAddress = ShippingAddressesEntity(userName).getDefault()
            abeClientInformation = ServiceClientInformationInterfaceFactory.getInstance()
            storeFrontInterface = StoreFrontFactory.getInstance(order.getStoreName())
            shippingInterface = ShippingMethods(abeClientInformation, storeFrontInterface).getShippingInterface(order.getShippingMethod())
            shippingCost = shippingInterface.getCost(order)
            basketInterface = order.getBasket()
            subTotal = basketInterface.getSubTotal()
            taxRate = TaxFactory.getInstance().getInstance(abeClientInformation, storeFrontInterface).getTaxRate(shippingAddress, storeFrontInterface)
            tax = Money()
            total = Money()
            (getattr(total, "add_j1_2", total.add) if type(total).__name__ == "Money" else total.add)(unicode(shippingCost))
            (getattr(total, "add_j1_2", total.add) if type(total).__name__ == "Money" else total.add)(unicode(subTotal))
            (getattr(tax, "add_j1_2", tax.add) if type(tax).__name__ == "Money" else tax.add)(unicode(total))
            (getattr(tax, "multiply_j1_1", tax.multiply) if type(tax).__name__ == "Money" else tax.multiply)(taxRate)
            (getattr(total, "add_j1_2", total.add) if type(total).__name__ == "Money" else total.add)(unicode(tax))
            empty = StringUtil.getInstance().EMPTY_STRING
            vector.add(OrderHistoryIdGenerator().getNext())
            ZERO = TableDataFactory.getInstance().ZERO_STRING
            vector.add(order.getId())
            vector.add(userName)
            vector.add(order.getStoreName())
            calendar = Calendar.getInstance()
            time = java_new_string(unicode(int(calendar.getTimeInMillis())))
            vector.add(ZERO)
            vector.add(time)
            vector.add(ZERO)
            vector.add(ZERO)
            vector.add(OrderHistoryData.PREPROCESSING)
            vector.add(order.getPaymentMethod())
            if paymentInterface is not None:
                vector.add(paymentInterface.getName())
                vector.add(paymentInterface.getType())
                vector.add(paymentInterface.getExpiration())
                random = random.Random().randrange(SuperCrypt.KEYMAX)
                vector.add(SuperCrypt(random).encrypt(paymentInterface.getNumber()))
                vector.add(unicode(int(random)))
            else:
                vector.add(empty)
                vector.add(empty)
                vector.add(empty)
                vector.add(empty)
                vector.add(ZERO)
            if billingAddress is not None:
                vector.add(billingAddress.getName())
                vector.add(billingAddress.getStreet())
                vector.add(billingAddress.getCity())
                vector.add(billingAddress.getState())
                vector.add(billingAddress.getCode())
                vector.add(billingAddress.getCountry())
            else:
                vector.add(empty)
                vector.add(empty)
                vector.add(empty)
                vector.add(empty)
                vector.add(empty)
                vector.add(empty)
            if shippingAddress is not None:
                vector.add(shippingAddress.getName())
                vector.add(shippingAddress.getStreet())
                vector.add(shippingAddress.getCity())
                vector.add(shippingAddress.getState())
                vector.add(shippingAddress.getCode())
                vector.add(shippingAddress.getCountry())
            else:
                vector.add(empty)
                vector.add(empty)
                vector.add(empty)
                vector.add(empty)
                vector.add(empty)
                vector.add(empty)
            vector.add(order.getShippingMethod())
            vector.add(unicode(subTotal))
            vector.add(unicode(shippingCost))
            vector.add(unicode(tax))
            vector.add(unicode(total))
            vector.add(order.getSpecial())
            vector.add(order.getUserComments())
            vector.add(order.getUserCancelComments())
            vector.add(order.getStoreComments())
            vector.add(order.getStoreCancelComments())
            self.insert(vector)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, self.INSERT)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put("Command Failed: " + java_str(vector), self, self.INSERT, e)
    

    @java_hints(values="BasicArrayList")
    def insert_j1(self, values):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            java_super_call(super(OrderHistoryEntity, self), "insert", values)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, self.INSERT)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, self.INSERT, e)

    def insert(self, *args):
        implementation = OrderHistoryEntity.__dict__.get("insert_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, OrderHistoryEntity)(*args)
        return super(OrderHistoryEntity, self).insert(*args)
    

    @java_hints(orderId="str", status="str")
    def setStatus(self, orderId, status):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            calendar = Calendar.getInstance()
            time = java_new_string(unicode(int(calendar.getTimeInMillis())))
            updateHashMap = StdUtil.getInstance().createHashMap()
            updateHashMap.put(OrderHistoryData.STATUS, status)
            if java_compare_to(status, OrderHistoryData.CANCELLED) == 0:
                updateHashMap.put(OrderHistoryData.CANCELDATE, time)
            elif java_compare_to(status, OrderHistoryData.SHIPPED) == 0:
                updateHashMap.put(OrderHistoryData.SHIPPEDDATE, time)
            java_super_call(super(OrderHistoryEntity, self), "updateWhere", OrderData.ID, orderId, updateHashMap)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "setStatus", e)
    

    @java_hints(orderId="str", paymentMethod="str")
    def setPaymentMethod(self, orderId, paymentMethod):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            calendar = Calendar.getInstance()
            time = java_new_string(unicode(int(calendar.getTimeInMillis())))
            updateHashMap = StdUtil.getInstance().createHashMap()
            updateHashMap.put(PaymentData.METHOD, paymentMethod)
            updateHashMap.put(OrderHistoryData.TRANSDATE, time)
            java_super_call(super(OrderHistoryEntity, self), "updateWhere", OrderData.ID, orderId, updateHashMap)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "setPaymentMethod", e)
    

    # throws Exception
    @java_hints(storeFrontInterface="StoreFrontInterface")
    def getStoreOrders(self, storeFrontInterface):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.business.user.commerce.inventory.basket.Basket import Basket
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistory import OrderHistory
        from ab.org.allbinary.logic.StdUtil import StdUtil
        orderReviewVector = BasicArrayListD()
        whereHashMap = StdUtil.getInstance().createHashMap()
        whereHashMap.put(StoreFrontData.getInstance().NAME, storeFrontInterface.getName())
        orderHashMapVector = java_super_call(super(OrderHistoryEntity, self), "getRows", whereHashMap)
        size = orderHashMapVector.size()
        for i in range(0, size):
            orderReviewHashMap = orderHashMapVector.get(i)
            orderReview = OrderHistory(Basket(), orderReviewHashMap)
            orderReviewVector.add(orderReview)
        return orderReviewVector
    

    # throws Exception
    @java_hints(userName="str")
    def getOrders_j1(self, userName):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.commerce.inventory.basket.Basket import Basket
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistory import OrderHistory
        from ab.org.allbinary.logic.StdUtil import StdUtil
        orderReviewVector = BasicArrayListD()
        whereHashMap = StdUtil.getInstance().createHashMap()
        whereHashMap.put(UserData.USERNAME, userName)
        orderHashMapVector = java_super_call(super(OrderHistoryEntity, self), "getRows", whereHashMap)
        size = orderHashMapVector.size()
        for index in range(0, size):
            orderReviewHashMap = orderHashMapVector.get(index)
            orderReview = OrderHistory(Basket(), orderReviewHashMap)
            orderReviewVector.add(orderReview)
        return orderReviewVector
    

    # throws Exception
    @java_hints(status="str", fromDate="str", toDate="str")
    def getOrders_j3(self, status, fromDate, toDate):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.user.commerce.inventory.basket.Basket import Basket
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistory import OrderHistory
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        orderReviewVector = BasicArrayListD()
        whereHashMap = StdUtil.getInstance().createHashMap()
        whereHashMap.put(OrderHistoryData.STATUS, status)
        orderHashMapVector = java_super_call(super(OrderHistoryEntity, self), "getRowsWhereBetween", whereHashMap, OrderHistoryData.ORDERDATE, fromDate, toDate)
        size = orderHashMapVector.size()
        for index in range(0, size):
            orderReviewHashMap = orderHashMapVector.get(index)
            orderReview = OrderHistory(Basket(), orderReviewHashMap)
            orderReviewVector.add(orderReview)
        return orderReviewVector
    

    # throws Exception
    @java_hints(fromDate="str", toDate="str")
    def getOrders_j2(self, fromDate, toDate):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.user.commerce.inventory.basket.Basket import Basket
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistory import OrderHistory
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        orderReviewVector = BasicArrayListD()
        orderHashMapVector = java_super_call(super(OrderHistoryEntity, self), "getRowsWhereBetween", OrderHistoryData.ORDERDATE, fromDate, toDate)
        size = orderHashMapVector.size()
        for index in range(0, size):
            orderReviewHashMap = orderHashMapVector.get(index)
            orderReview = OrderHistory(Basket(), orderReviewHashMap)
            orderReviewVector.add(orderReview)
        return orderReviewVector

    def getOrders(self, *args):
        implementation = OrderHistoryEntity.__dict__.get("getOrders_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, OrderHistoryEntity)(*args)
        return super(OrderHistoryEntity, self).getOrders(*args)
    

    # throws Exception
    @java_hints(id="str")
    def getOrder(self, id):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.commerce.inventory.basket.Basket import Basket
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistory import OrderHistory
        from ab.org.allbinary.logic.StdUtil import StdUtil
        whereHashMap = StdUtil.getInstance().createHashMap()
        whereHashMap.put(OrderData.ID, id)
        orderReviewHashMap = java_super_call(super(OrderHistoryEntity, self), "getRow", whereHashMap)
        if orderReviewHashMap is not None:
            orderHistory = OrderHistory(Basket(), orderReviewHashMap)
            return orderHistory
        else:
            return None
    

    def createTableStatement(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.address.BillingAddressData import BillingAddressData
        from ab.org.allbinary.business.user.address.ShippingAddressData import ShippingAddressData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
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
        stringBuffer.append(UserData.USERNAME)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(StoreFrontData.getInstance().NAME)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(OrderHistoryData.SHIPPEDDATE)
        stringBuffer.append(" BIGINT(19) UNSIGNED ,")
        stringBuffer.append(OrderHistoryData.ORDERDATE)
        stringBuffer.append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL)
        stringBuffer.append(OrderHistoryData.TRANSDATE)
        stringBuffer.append(" BIGINT(19) UNSIGNED ,")
        stringBuffer.append(OrderHistoryData.CANCELDATE)
        stringBuffer.append(" BIGINT(19) UNSIGNED ,")
        stringBuffer.append(OrderHistoryData.STATUS)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(PaymentData.METHOD)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(PaymentData.NAME)
        stringBuffer.append(" VARCHAR(255) ,")
        stringBuffer.append(PaymentData.TYPE)
        stringBuffer.append(" VARCHAR(255) ,")
        stringBuffer.append(PaymentData.EXPIRATION)
        stringBuffer.append(" VARCHAR(255) ,")
        stringBuffer.append(PaymentData.NUMBER)
        stringBuffer.append(" VARCHAR(255) ,")
        stringBuffer.append(entryData.ENCRYPTION)
        stringBuffer.append(" BIGINT(19) UNSIGNED ,")
        stringBuffer.append(BillingAddressData.NAME)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(BillingAddressData.STREET)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(BillingAddressData.CITY)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(BillingAddressData.STATE)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(BillingAddressData.CODE)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(BillingAddressData.COUNTRY)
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
        stringBuffer.append(OrderHistoryData.SUBTOTAL)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(OrderHistoryData.SHIPPINGCOST)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(OrderHistoryData.TAX)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(OrderHistoryData.TOTAL)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(entryData.SPECIAL)
        stringBuffer.append(" VARCHAR(255) ,")
        stringBuffer.append(OrderData.CUSTOMERCOMMENT)
        stringBuffer.append(self.sqlTypeStrings.BLOB_NOT_NULL)
        stringBuffer.append(OrderData.CUSTOMERCANCELCOMMENT)
        stringBuffer.append(self.sqlTypeStrings.BLOB_NOT_NULL)
        stringBuffer.append(OrderData.STORECOMMENT)
        stringBuffer.append(self.sqlTypeStrings.BLOB_NOT_NULL)
        stringBuffer.append(OrderData.STORECANCELCOMMENT)
        stringBuffer.append(self.sqlTypeStrings.BLOB_NOT_NULL)
        stringBuffer.append("PRIMARY KEY(")
        stringBuffer.append(entryData.ID)
        stringBuffer.append(") )")
        return unicode(stringBuffer)
    

    def createTable(self):
        return java_super_call(super(OrderHistoryEntity, self), "createTable", self.createTableStatement())
    

    def dropTable(self):
        return java_super_call(super(OrderHistoryEntity, self), "dropTable")
    

    # throws Exception
    @java_hints(whereHashMap="HashMap", orderHashMap="HashMap")
    def update(self, whereHashMap, orderHashMap):
        from ab.java.util.HashMap import HashMap
        try:
            self.updateWhere(whereHashMap, orderHashMap)
        except Exception as e:
            raise e
# from java.util.Calendar import Calendar
# from java.util.HashMap import HashMap
# from java.util.Random import Random
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.init.db.HistoryDbInitInfo import HistoryDbInitInfo
# from org.allbinary.business.user.UserData import UserData
# from org.allbinary.business.user.address.BillingAddressData import BillingAddressData
# from org.allbinary.business.user.address.ShippingAddressData import ShippingAddressData
# from org.allbinary.business.user.address.StreetAddress import StreetAddress
# from org.allbinary.business.user.commerce.inventory.basket.Basket import Basket
# from org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface
# from org.allbinary.business.user.commerce.inventory.order.Order import Order
# from org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
# from org.allbinary.business.user.commerce.inventory.order.OrderHistory import OrderHistory
# from org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
# from org.allbinary.business.user.commerce.money.Money import Money
# from org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
# from org.allbinary.business.user.commerce.money.payment.PaymentInterface import PaymentInterface
# from org.allbinary.business.user.commerce.money.tax.TaxFactory import TaxFactory
# from org.allbinary.business.user.commerce.shipping.ShippingMethodData import ShippingMethodData
# from org.allbinary.business.user.commerce.shipping.ShippingMethods import ShippingMethods
# from org.allbinary.business.user.commerce.shipping.modules.ShippingInterface import ShippingInterface
# from org.allbinary.data.generator.OrderHistoryIdGenerator import OrderHistoryIdGenerator
# from org.allbinary.data.tables.TableDataFactory import TableDataFactory
# from org.allbinary.data.tables.user.address.billing.BillingAddressesEntity import BillingAddressesEntity
# from org.allbinary.data.tables.user.address.shipping.ShippingAddressesEntity import ShippingAddressesEntity
# from org.allbinary.data.tables.user.commerce.money.payment.PaymentEntity import PaymentEntity
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.control.crypt.SuperCrypt import SuperCrypt
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.ServiceClientInformationInterfaceFactory import ServiceClientInformationInterfaceFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


