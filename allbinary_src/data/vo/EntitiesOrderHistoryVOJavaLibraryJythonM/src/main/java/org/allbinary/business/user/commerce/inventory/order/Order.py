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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
# from java.io.Serializable import Serializable
from ab.org.allbinary.business.user.commerce.inventory.order.OrderInterface import OrderInterface


class Order(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(OrderInterface, object))

    def _init_fields(self):
        if "basket" not in vars(self): self.basket = None
        if "paymentMethod" not in vars(self): self.paymentMethod = None
        if "shippingType" not in vars(self): self.shippingType = None
        if "storeName" not in vars(self): self.storeName = None
        if "special" not in vars(self): self.special = None
        if "id" not in vars(self): self.id = None
        if "userComment" not in vars(self): self.userComment = None
        if "userCancelComment" not in vars(self): self.userCancelComment = None
        if "storeComment" not in vars(self): self.storeComment = None
        if "storeCancelComment" not in vars(self): self.storeCancelComment = None

    def __init__(self, *args):
        if len(args) == 1:
            Order._constructor1(self, *args)
        elif len(args) == 6:
            Order._constructor6(self, *args)
    

    @java_hints(basket="BasketInterface")
    def _constructor1(self, basket):
        from ab.org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        Order._init_fields(self)
        self.basket = basket
        self.id = None
        self.shippingType = StringUtil.getInstance().EMPTY_STRING
    

    @java_hints(storeName="str", basket="BasketInterface", id="str", shippingType="str", special="str", paymentMethod="str")
    def _constructor6(self, storeName, basket, id, shippingType, special, paymentMethod):
        from ab.org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface
        Order._init_fields(self)
        self.storeName = storeName
        self.basket = basket
        self.id = id
        self.shippingType = shippingType
        self.special = special
        self.paymentMethod = paymentMethod
    

    def isIdValid(self):
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        if self.getId() is None or java_compare_to(self.getId(), StringUtil.getInstance().EMPTY_STRING) == 0 or len(self.getId()) > OrderHistoryData.MAXIDLEN or not (StringValidationUtil.getInstance().isNumber(self.getId())):
            return False
        return True
    

    def isValid(self):
        return True
    

    def getIdValidationInfo(self):
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        EMPTY_STRING = StringUtil.getInstance().EMPTY_STRING
        if self.getId() is None or java_compare_to(self.getId(), EMPTY_STRING) == 0 or len(self.getId()) > OrderHistoryData.MAXIDLEN or not (StringValidationUtil.getInstance().isNumber(self.getId())):
            return "Please enter a valid order Id < " + unicode(OrderHistoryData.MAXIDLEN) + " digits in length.<br>"
        return EMPTY_STRING
    

    @java_hints(shippingType="str")
    def setShippingMethod(self, shippingType):
        self.shippingType = shippingType
    

    @java_hints(value="str")
    def setPaymentMethod(self, value):
        self.paymentMethod = value
    

    @java_hints(special="str")
    def setSpecial(self, special):
        self.special = special
    

    @java_hints(value="str")
    def setId(self, value):
        self.id = value
    

    @java_hints(value="str")
    def setStoreName(self, value):
        self.storeName = value
    

    @java_hints(value="str")
    def setUserComments(self, value):
        self.userComment = value
    

    @java_hints(value="str")
    def setUserCancelComments(self, value):
        self.userCancelComment = value
    

    @java_hints(value="str")
    def setStoreComments(self, value):
        self.storeComment = value
    

    @java_hints(value="str")
    def setStoreCancelComments(self, value):
        self.storeCancelComment = value
    

    def getBasket(self):
        from ab.org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface
        return self.basket
    

    def getShippingMethod(self):
        return self.shippingType
    

    def getPaymentMethod(self):
        return self.paymentMethod
    

    def getSpecial(self):
        return self.special
    

    def getId(self):
        return self.id
    

    def getStoreName(self):
        return self.storeName
    

    def getUserComments(self):
        return self.userComment
    

    def getUserCancelComments(self):
        return self.userCancelComment
    

    def getStoreComments(self):
        return self.storeComment
    

    def getStoreCancelComments(self):
        return self.storeCancelComment
    

    @java_hints(paymentMethod="str")
    def reviewOrder(self, paymentMethod):
        return "Create your own Order.reviewOrder"
    

    @java_hints(paymentMethod="str")
    def viewOrder(self, paymentMethod):
        return "Create your own Order.viewOrder"
    

    @java_hints(userName="str", paymentMethod="str", storeFrontInterface="StoreFrontInterface")
    def emailOrder(self, userName, paymentMethod, storeFrontInterface):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        return "Create your own Order.emailOrder"
    

    def toHashMapOrder(self):
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.shipping.ShippingMethodData import ShippingMethodData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(PaymentData.METHOD, self.paymentMethod)
        hashMap.put(ShippingMethodData.NAME, self.shippingType)
        hashMap.put(StoreFrontData.getInstance().NAME, self.storeName)
        hashMap.put(EntryData.getInstance().SPECIAL, self.special)
        hashMap.put(OrderData.ID, self.id)
        hashMap.put(OrderData.CUSTOMERCOMMENT, self.userComment)
        hashMap.put(OrderData.CUSTOMERCANCELCOMMENT, self.userCancelComment)
        hashMap.put(OrderData.STORECOMMENT, self.storeComment)
        hashMap.put(OrderData.STORECANCELCOMMENT, self.storeCancelComment)
        return hashMap
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        hashMap = self.toHashMapOrder()
        keySet = hashMap.keySet()
        keyArray = keySet.toArray()
        size = len(keyArray)
        node = document.createElement(OrderData.ORDER)
        for i in range(0, size):
            name = keyArray[i]
            value = hashMap.get(name)
            value = StringUtil.getInstance().getNonNull(value)
            node.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, name, value))
        return node
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface
# from org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
# from org.allbinary.business.user.commerce.shipping.ShippingMethodData import ShippingMethodData
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


