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
# package org.allbinary.business.user.commerce.inventory.order

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import datetime
from ab.java.util.Date import Date
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.business.user.commerce.inventory.order.Order import Order
from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryInterface import OrderHistoryInterface


@java_inherited_overloads
class OrderHistory(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Order, OrderHistoryInterface))
    def _java_defaults(self):
        vars(self).setdefault("userName", None)
        vars(self).setdefault("shippingAddress", None)
        vars(self).setdefault("billingAddress", None)
        vars(self).setdefault("payment", None)
        vars(self).setdefault("shipDate", None)
        vars(self).setdefault("orderDate", None)
        vars(self).setdefault("transDate", None)
        vars(self).setdefault("cancelDate", None)
        vars(self).setdefault("status", None)
        vars(self).setdefault("subTotal", None)
        vars(self).setdefault("shippingCost", None)
        vars(self).setdefault("taxes", None)
        vars(self).setdefault("total", None)

    def _init_fields(self):
        if "userName" not in vars(self): self.userName = None
        if "shippingAddress" not in vars(self): self.shippingAddress = None
        if "billingAddress" not in vars(self): self.billingAddress = None
        if "payment" not in vars(self): self.payment = None
        if "shipDate" not in vars(self): self.shipDate = None
        if "orderDate" not in vars(self): self.orderDate = None
        if "transDate" not in vars(self): self.transDate = None
        if "cancelDate" not in vars(self): self.cancelDate = None
        if "status" not in vars(self): self.status = None
        if "subTotal" not in vars(self): self.subTotal = None
        if "shippingCost" not in vars(self): self.shippingCost = None
        if "taxes" not in vars(self): self.taxes = None
        if "total" not in vars(self): self.total = None

    def __init__(self, *args):
        if len(args) == 1:
            OrderHistory._constructor1(self, *args)
        elif len(args) == 2:
            OrderHistory.__jconstructor2(self, *args)

    def __jconstructor2(self, *args):
        if True and (args[0] is None or any(base.__name__ == "BasketInterface" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "OrderHistory" for base in type(args[1]).__mro__)):
            OrderHistory._constructor2_1(self, *args)
        else:
            OrderHistory._constructor2_2(self, *args)
    

    @java_hints(basketInterface="BasketInterface")
    def _constructor1(self, basketInterface):
        OrderHistory._java_defaults(self)
        from ab.org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface
        super(OrderHistory, self).__init__(basketInterface)
        OrderHistory._init_fields(self)
    

    @java_hints(basketInterface="BasketInterface", orderHistory="OrderHistory")
    def _constructor2_1(self, basketInterface, orderHistory):
        OrderHistory._java_defaults(self)
        from ab.org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface
        super(OrderHistory, self).__init__(orderHistory.getStoreName(), basketInterface, orderHistory.getId(), orderHistory.getShippingMethod(), orderHistory.getSpecial(), orderHistory.getPaymentMethod())
        OrderHistory._init_fields(self)
        self.userName = orderHistory.getUserName()
        self.shippingAddress = orderHistory.getShippingAddress()
        self.billingAddress = orderHistory.getBillingAddress()
        self.payment = orderHistory.getPaymentInfo()
        self.shipDate = orderHistory.getShipDate()
        self.orderDate = orderHistory.getOrderDate()
        self.transDate = orderHistory.getTransDate()
        self.cancelDate = orderHistory.getCancelDate()
        self.status = orderHistory.getStatus()
        self.subTotal = orderHistory.getSubTotal()
        self.shippingCost = orderHistory.getShippingCost()
        self.taxes = orderHistory.getTaxes()
        self.total = orderHistory.getTotal()
        java_super_call(super(OrderHistory, self), "setUserComments", orderHistory.getUserComments())
        java_super_call(super(OrderHistory, self), "setUserCancelComments", orderHistory.getUserCancelComments())
        java_super_call(super(OrderHistory, self), "setStoreComments", orderHistory.getStoreComments())
        java_super_call(super(OrderHistory, self), "setStoreCancelComments", orderHistory.getStoreCancelComments())
    

    @java_hints(basketInterface="BasketInterface", orderHistoryHashMap="HashMap")
    def _constructor2_2(self, basketInterface, orderHistoryHashMap):
        OrderHistory._java_defaults(self)
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.address.BillingAddressData import BillingAddressData
        from ab.org.allbinary.business.user.address.ShippingAddressData import ShippingAddressData
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        from ab.org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        from ab.org.allbinary.business.user.commerce.money.MoneyException import MoneyException
        from ab.org.allbinary.business.user.commerce.money.payment.Payment import Payment
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.shipping.ShippingMethodData import ShippingMethodData
        super(OrderHistory, self).__init__(orderHistoryHashMap.get(StoreFrontData.getInstance().NAME), basketInterface, orderHistoryHashMap.get(OrderData.ID), orderHistoryHashMap.get(ShippingMethodData.NAME), orderHistoryHashMap.get(EntryData.getInstance().SPECIAL), orderHistoryHashMap.get(PaymentData.METHOD))
        OrderHistory._init_fields(self)
        self.shippingAddress = StreetAddress(orderHistoryHashMap.get(ShippingAddressData.NAME), orderHistoryHashMap.get(ShippingAddressData.STREET), orderHistoryHashMap.get(ShippingAddressData.CITY), orderHistoryHashMap.get(ShippingAddressData.STATE), orderHistoryHashMap.get(ShippingAddressData.CODE), orderHistoryHashMap.get(ShippingAddressData.COUNTRY))
        self.billingAddress = StreetAddress(orderHistoryHashMap.get(BillingAddressData.NAME), orderHistoryHashMap.get(BillingAddressData.STREET), orderHistoryHashMap.get(BillingAddressData.CITY), orderHistoryHashMap.get(BillingAddressData.STATE), orderHistoryHashMap.get(BillingAddressData.CODE), orderHistoryHashMap.get(BillingAddressData.COUNTRY))
        self.payment = Payment(orderHistoryHashMap)
        self.userName = orderHistoryHashMap.get(UserData.USERNAME)
        self.orderDate = orderHistoryHashMap.get(OrderHistoryData.ORDERDATE)
        self.shipDate = orderHistoryHashMap.get(OrderHistoryData.SHIPPEDDATE)
        self.transDate = orderHistoryHashMap.get(OrderHistoryData.TRANSDATE)
        self.cancelDate = orderHistoryHashMap.get(OrderHistoryData.CANCELDATE)
        self.status = orderHistoryHashMap.get(OrderHistoryData.STATUS)
        self.subTotal = Money(orderHistoryHashMap.get(OrderHistoryData.SUBTOTAL))
        self.total = Money(orderHistoryHashMap.get(OrderHistoryData.TOTAL))
        self.shippingCost = Money(orderHistoryHashMap.get(OrderHistoryData.SHIPPINGCOST))
        self.taxes = Money(orderHistoryHashMap.get(OrderHistoryData.TAX))
        java_super_call(super(OrderHistory, self), "setUserComments", orderHistoryHashMap.get(OrderData.CUSTOMERCOMMENT))
        java_super_call(super(OrderHistory, self), "setUserCancelComments", orderHistoryHashMap.get(OrderData.CUSTOMERCANCELCOMMENT))
        java_super_call(super(OrderHistory, self), "setStoreComments", orderHistoryHashMap.get(OrderData.STORECOMMENT))
        java_super_call(super(OrderHistory, self), "setStoreCancelComments", orderHistoryHashMap.get(OrderData.STORECANCELCOMMENT))
    

    @java_hints(value="str")
    def setUserName(self, value):
        self.userName = value
    

    @java_hints(shippingAddress="StreetAddress")
    def setDefaultShippingAddress(self, shippingAddress):
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        self.shippingAddress = shippingAddress
    

    @java_hints(billingAddress="StreetAddress")
    def setBillingAddress(self, billingAddress):
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        self.billingAddress = billingAddress
    

    @java_hints(payment="Payment")
    def setPaymentInfo(self, payment):
        from ab.org.allbinary.business.user.commerce.money.payment.Payment import Payment
        self.payment = payment
    

    @java_hints(value="str")
    def setShipDate(self, value):
        self.shipDate = value
    

    @java_hints(value="str")
    def setOrderDate(self, value):
        self.orderDate = value
    

    @java_hints(value="str")
    def setTransDate(self, value):
        self.transDate = value
    

    @java_hints(value="str")
    def setCancelDate(self, value):
        self.cancelDate = value
    

    @java_hints(value="str")
    def setStatus(self, value):
        self.status = value
    

    @java_hints(value="Money")
    def setSubTotal(self, value):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        self.subTotal = value
    

    @java_hints(value="Money")
    def setShippingCost(self, value):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        self.shippingCost = value
    

    @java_hints(value="Money")
    def setTaxes(self, value):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        self.taxes = value
    

    @java_hints(value="Money")
    def setTotal(self, value):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        self.total = value
    

    def getUserName(self):
        return self.userName
    

    def getShippingAddress(self):
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        return self.shippingAddress
    

    def getBillingAddress(self):
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        return self.billingAddress
    

    def getPaymentInfo(self):
        from ab.org.allbinary.business.user.commerce.money.payment.Payment import Payment
        return self.payment
    

    def getShipDate(self):
        return self.shipDate
    

    def getOrderDate(self):
        return self.orderDate
    

    def getTransDate(self):
        return self.transDate
    

    def getCancelDate(self):
        return self.cancelDate
    

    def getStatus(self):
        return self.status
    

    def getSubTotal(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        return self.subTotal
    

    def getShippingCost(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        return self.shippingCost
    

    def getTaxes(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        return self.taxes
    

    def getTotal(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        return self.total
    

    def toHashMap(self):
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(UserData.USERNAME, self.userName)
        hashMap.put(OrderHistoryData.ORDERDATE, self.orderDate)
        hashMap.put(OrderHistoryData.SHIPPEDDATE, self.shipDate)
        hashMap.put(OrderHistoryData.TRANSDATE, self.transDate)
        hashMap.put(OrderHistoryData.CANCELDATE, self.cancelDate)
        hashMap.put(OrderHistoryData.ORDERDATEFORMATTED, unicode(Date(int(int(self.orderDate)))))
        hashMap.put(OrderHistoryData.SHIPPEDDATEFORMATTED, unicode(Date(int(int(self.shipDate)))))
        hashMap.put(OrderHistoryData.TRANSDATEFORMATTED, unicode(Date(int(int(self.transDate)))))
        hashMap.put(OrderHistoryData.CANCELDATEFORMATTED, unicode(Date(int(int(self.cancelDate)))))
        hashMap.put(OrderHistoryData.STATUS, self.status)
        hashMap.put(OrderHistoryData.SUBTOTAL, unicode(self.subTotal))
        hashMap.put(OrderHistoryData.TOTAL, unicode(self.total))
        hashMap.put(OrderHistoryData.SHIPPINGCOST, unicode(self.shippingCost))
        hashMap.put(OrderHistoryData.TAX, unicode(self.taxes))
        return hashMap
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.business.user.address.BillingAddressData import BillingAddressData
        from ab.org.allbinary.business.user.address.ShippingAddressData import ShippingAddressData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        hashMap = self.toHashMap()
        keySet = hashMap.keySet()
        keyArray = keySet.toArray()
        size = len(keyArray)
        node = document.createElement(OrderHistoryData.ORDERHISTORY)
        node.appendChild(java_super_call(super(OrderHistory, self), "toXmlNode", document))
        billingAddressNode = document.createElement(BillingAddressData.BILLINGADDRESS)
        billingAddressNode.appendChild(self.billingAddress.toXmlNode(document))
        shippingAddressNode = document.createElement(ShippingAddressData.SHIPPINGADDRESS)
        shippingAddressNode.appendChild(self.shippingAddress.toXmlNode(document))
        node.appendChild(billingAddressNode)
        node.appendChild(shippingAddressNode)
        node.appendChild(self.payment.toXmlNode(document))
        for i in range(0, size):
            name = keyArray[i]
            value = hashMap.get(name)
            value = StringUtil.getInstance().getNonNull(value)
            node.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, name, value))
        return node
    

    def getPaymentMethod(self):
        return java_super_call(super(OrderHistory, self), "getPaymentMethod")
# from java.util.Date import Date
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.user.UserData import UserData
# from org.allbinary.business.user.address.BillingAddressData import BillingAddressData
# from org.allbinary.business.user.address.ShippingAddressData import ShippingAddressData
# from org.allbinary.business.user.address.StreetAddress import StreetAddress
# from org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface
# from org.allbinary.business.user.commerce.money.Money import Money
# from org.allbinary.business.user.commerce.money.MoneyException import MoneyException
# from org.allbinary.business.user.commerce.money.payment.Payment import Payment
# from org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
# from org.allbinary.business.user.commerce.shipping.ShippingMethodData import ShippingMethodData
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


