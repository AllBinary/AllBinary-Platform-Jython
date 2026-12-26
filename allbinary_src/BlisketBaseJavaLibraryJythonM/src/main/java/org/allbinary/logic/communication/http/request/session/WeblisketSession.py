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
# package org.allbinary.logic.communication.http.request.session

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface


class WeblisketSession(WeblisketSessionInterface):

    def _init_fields(self):
        if "session" not in vars(self): self.session = None

    def __init__(self, *args):
        if len(args) == 2:
            WeblisketSession.__jconstructor2(self, *args)

    def __jconstructor2(self, *args):
        if True and (args[0] is None or any(base.__name__ == "HashMap" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "PageContext" for base in type(args[1]).__mro__)):
            WeblisketSession._constructor2_1(self, *args)
        else:
            WeblisketSession._constructor2_2(self, *args)
    

    @java_hints(hashMap="HashMap", pageContext="PageContext")
    def _constructor2_1(self, hashMap, pageContext):
        from ab.java.util.HashMap import HashMap
        WeblisketSession.__jconstructor2(self, hashMap, pageContext.getRequest())
    

    @java_hints(hashMap="HashMap", httpServletRequest="HttpServletRequest")
    def _constructor2_2(self, hashMap, httpServletRequest):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        WeblisketSession._init_fields(self)
        propertiesHashMap = hashMap
        request = httpServletRequest
        self.session = request.getSession(True)
        if self.getStoreName() is None:
            self.setStoreName(propertiesHashMap.get(StoreFrontData.getInstance().NAME))
    

    def getId(self):
        return self.session.getId()
    

    @java_hints(password="str")
    def setPassword(self, password):
        from ab.org.allbinary.business.user.UserData import UserData
        self.session.setAttribute(UserData.PASSWORD, password)
    

    @java_hints(userName="str")
    def setUserName(self, userName):
        from ab.org.allbinary.business.user.UserData import UserData
        self.session.setAttribute(UserData.USERNAME, userName)
    

    @java_hints(value="str")
    def setPaymentMethod(self, value):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayData import PaymentGatewayData
        self.session.setAttribute(unicode(PaymentGatewayData.NAME), value)
    

    def setAuthenticated_j0(self):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        self.session.setAttribute(WeblisketSessionData.AUTHENTICATED, BooleanFactory.getInstance().TRUE_STRING)
    

    @java_hints(aRole="UserRole")
    def setRole(self, aRole):
        from ab.org.allbinary.business.user.role.UserRole import UserRole
        from ab.org.allbinary.business.user.role.UserRoleData import UserRoleData
        self.session.setAttribute(UserRoleData.NAME, aRole)
    

    @java_hints(value="int")
    def setAttempts(self, value):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        self.session.setAttribute(WeblisketSessionData.ATTEMPTS, value)
    

    @java_hints(value="str")
    def setTimeout(self, value):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        self.session.setAttribute(WeblisketSessionData.TIMEOUT, value)
    

    @java_hints(value="str")
    def setStoreName(self, value):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        self.session.setAttribute(StoreFrontData.getInstance().NAME, value)
    

    def getWebAppPath(self):
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        return self.session.getAttribute(GLOBALS2.WEBAPPPATH)
    

    def getUserName(self):
        from ab.org.allbinary.business.user.UserData import UserData
        return self.session.getAttribute(UserData.USERNAME)
    

    def getPassword(self):
        from ab.org.allbinary.business.user.UserData import UserData
        return self.session.getAttribute(UserData.PASSWORD)
    

    def getPaymentMethod(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayData import PaymentGatewayData
        return self.session.getAttribute(unicode(PaymentGatewayData.NAME))
    

    def getAuthentication(self):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        return self.session.getAttribute(WeblisketSessionData.AUTHENTICATED)
    

    def getAttempts(self):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        return self.session.getAttribute(WeblisketSessionData.ATTEMPTS)
    

    def getTimeout(self):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        return self.session.getAttribute(WeblisketSessionData.TIMEOUT)
    

    def getStoreName(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        return self.session.getAttribute(StoreFrontData.getInstance().NAME)
    

    # throws Exception
    def getRole(self):
        from ab.org.allbinary.business.user.role.UserRole import UserRole
        from ab.org.allbinary.business.user.role.UserRoleB import UserRoleB
        from ab.org.allbinary.business.user.role.UserRoleData import UserRoleData
        userRole = self.session.getAttribute(UserRoleData.NAME)
        if userRole is not None:
            return UserRoleB.getRole(userRole.getBasicUserRole().getRole())
        else:
            return None
    

    # throws Exception
    def getOrder(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.business.user.commerce.inventory.basket.Basket import Basket
        from ab.org.allbinary.business.user.commerce.inventory.order.Order import Order
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderInterface import OrderInterface
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        storeFrontInterface = StoreFrontFactory.getInstance(self.getStoreName())
        basketName = storeFrontInterface.getBasketName()
        if not (StringValidationUtil.getInstance().isEmpty(basketName)):
            orderInterface = self.session.getAttribute(basketName)
            if orderInterface is None:
                orderInterface = Order(Basket())
            self.session.setAttribute(basketName, orderInterface)
            return orderInterface
        else:
            raise Exception("Basket Name Not Found")
    

    @java_hints(value="bool")
    def setAuthenticated_j1(self, value):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        self.session.setAttribute(WeblisketSessionData.AUTHENTICATED, BooleanFactory.getInstance().FALSE_STRING)

    def setAuthenticated(self, *args):
        implementation = WeblisketSession.__dict__.get("setAuthenticated_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, WeblisketSession)(*args)
        return super(WeblisketSession, self).setAuthenticated(*args)
    

    def clear(self):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.role.UserRoleData import UserRoleData
        self.session.removeAttribute(WeblisketSessionData.AUTHENTICATED)
        self.session.removeAttribute(WeblisketSessionData.TIMEOUT)
        self.session.removeAttribute(UserRoleData.NAME)
        self.session.removeAttribute(UserData.USERNAME)
    

    def getCreationTime(self):
        return self.session.getCreationTime()
    

    def getLastAccessedTime(self):
        return self.session.getLastAccessedTime()
    

    def removeBasket(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        storeFrontInterface = StoreFrontFactory.getInstance(self.getStoreName())
        basketName = storeFrontInterface.getBasketName()
        if not (StringValidationUtil.getInstance().isEmpty(basketName)):
            self.session.removeAttribute(basketName)
# from java.util.HashMap import HashMap
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.http.HttpSession import HttpSession
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.UserData import UserData
# from org.allbinary.business.user.commerce.inventory.basket.Basket import Basket
# from org.allbinary.business.user.commerce.inventory.order.Order import Order
# from org.allbinary.business.user.commerce.inventory.order.OrderInterface import OrderInterface
# from org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayData import PaymentGatewayData
# from org.allbinary.business.user.role.UserRole import UserRole
# from org.allbinary.business.user.role.UserRoleB import UserRoleB
# from org.allbinary.business.user.role.UserRoleData import UserRoleData
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.globals.GLOBALS2 import GLOBALS2


