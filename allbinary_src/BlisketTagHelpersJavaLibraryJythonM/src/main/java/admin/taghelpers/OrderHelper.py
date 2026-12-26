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
# package admin.taghelpers

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.admin.taghelpers.TagHelper import TagHelper


@java_inherited_overloads
class OrderHelper(TagHelper):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("weblisketSession", None)
        vars(self).setdefault("storeFrontInterface", None)
        vars(self).setdefault("propertiesHashMap", None)
        vars(self).setdefault("pageContext", None)
        vars(self).setdefault("request", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "weblisketSession" not in vars(self): self.weblisketSession = None
        if "storeFrontInterface" not in vars(self): self.storeFrontInterface = None
        if "propertiesHashMap" not in vars(self): self.propertiesHashMap = None
        if "pageContext" not in vars(self): self.pageContext = None
        if "request" not in vars(self): self.request = None
    

    @java_hints(propertiesHashMap="HashMap", pageContext="PageContext")
    def __init__(self, propertiesHashMap, pageContext):
        OrderHelper._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        super(OrderHelper, self).__init__()
        OrderHelper._init_fields(self)
        self.propertiesHashMap = propertiesHashMap
        self.pageContext = pageContext
        self.request = pageContext.getRequest()
        storeName = propertiesHashMap.get(StoreFrontData.getInstance().NAME)
        if not (StringValidationUtil.getInstance().isEmpty(storeName)):
            self.storeFrontInterface = StoreFrontFactory.getInstance(storeName)
        self.weblisketSession = WeblisketSession(self.propertiesHashMap, self.pageContext)
    

    def setPaymentGateway(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderInterface import OrderInterface
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayData import PaymentGatewayData
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayInterface import PaymentGatewayInterface
        from ab.org.allbinary.business.user.commerce.money.payment.types.BasicPaymentType import BasicPaymentType
        from ab.org.allbinary.data.tables.user.commerce.money.payment.gateway.PaymentGatewayEntity import PaymentGatewayEntity
        from ab.org.allbinary.data.tables.user.commerce.money.payment.gateway.PaymentGatewayEntityFactory import PaymentGatewayEntityFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            paymentGatewayBoolean = False
            orderInterface = self.weblisketSession.getOrder()
            requestPaymentGateway = self.request.getParameter(unicode(PaymentGatewayData.NAME))
            if not (StringValidationUtil.getInstance().isEmpty(requestPaymentGateway)):
                self.weblisketSession.setPaymentMethod(requestPaymentGateway)
                orderInterface.setPaymentMethod(requestPaymentGateway)
                paymentGatewayBoolean = True
            paymentGatewayEntityInterface = PaymentGatewayEntityFactory.getInstance()
            paymentTypeVector = paymentGatewayEntityInterface.findPaymentTypeVectorByStore(self.weblisketSession.getStoreName())
            if paymentTypeVector.size() == 1:
                paymentType = paymentTypeVector.get(0)
                paymentGatewayInterface = paymentGatewayEntityInterface.getPaymentGatewayInterface(self.weblisketSession.getStoreName(), paymentType)
                paymentGateway = paymentGatewayInterface.getName()
                self.weblisketSession.setPaymentMethod(paymentGateway)
                orderInterface.setPaymentMethod(paymentGateway)
                paymentGatewayBoolean = True
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                stringBuffer = StringMaker()
                stringBuffer.append("Successfully set PaymentGateway Order: ")
                stringBuffer.append(orderInterface.getId())
                stringBuffer.append(" to: ")
                stringBuffer.append(orderInterface.getPaymentMethod())
                self.logUtil.putF(unicode(stringBuffer), self, "setPaymentGateway()")
            return paymentGatewayBoolean
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                stringBuffer = StringMaker()
                stringBuffer.append("Failed to set PaymentGateway for Order: ")
                try:
                    orderInterface = self.weblisketSession.getOrder()
                    if orderInterface is not None:
                        stringBuffer.append(orderInterface.getId())
                        stringBuffer.append(" to: ")
                        stringBuffer.append(orderInterface.getPaymentMethod())
                except Exception as ex:
                    stringBuffer.append(" Exception Getting")
                self.logUtil.put(unicode(stringBuffer), self, "setPaymentGateway()", e)
            return False
    

    def process(self):
        from ab.org.allbinary.business.user.commerce.inventory.order.Order import Order
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderInterface import OrderInterface
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderProcessorUtil import OrderProcessorUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            order = self.weblisketSession.getOrder()
            order.setStoreName(self.storeFrontInterface.getName())
            result = OrderProcessorUtil.getInstance().process(self.weblisketSession.getUserName(), order)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF("Successfully Processed Order: " + (result if result is not None else "null"), self, "processOrder()")
            return result
        except Exception as e:
            stringBuffer = StringMaker()
            stringBuffer.append("Failed to Process Order: ")
            try:
                stringBuffer.append(self.weblisketSession.getOrder().getId())
            except Exception as ex:
                stringBuffer.append(" Exception Getting Id")
            error = unicode(stringBuffer)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.PROCESS, e)
            return error
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.commerce.inventory.order.Order import Order
# from org.allbinary.business.user.commerce.inventory.order.OrderInterface import OrderInterface
# from org.allbinary.business.user.commerce.inventory.order.OrderProcessorUtil import OrderProcessorUtil
# from org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayData import PaymentGatewayData
# from org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayInterface import PaymentGatewayInterface
# from org.allbinary.business.user.commerce.money.payment.types.BasicPaymentType import BasicPaymentType
# from org.allbinary.data.tables.user.commerce.money.payment.gateway.PaymentGatewayEntity import PaymentGatewayEntity
# from org.allbinary.data.tables.user.commerce.money.payment.gateway.PaymentGatewayEntityFactory import PaymentGatewayEntityFactory
# from org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


