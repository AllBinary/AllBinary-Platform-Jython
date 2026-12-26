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
# package org.allbinary.business.user.commerce.money.payment.gateway.transaction

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PaymentTransactionInterfaceRequestFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
    

    @staticmethod
    def getInstance_j0():
        return PaymentTransactionInterfaceRequestFactory.instance
    

    def __init__(self):
        PaymentTransactionInterfaceRequestFactory._init_fields(self)
    

    # throws Exception
    @java_hints(transformInfoInterface="TransformInfoInterface")
    def getInstance_j1(self, transformInfoInterface):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionInterfaceFactory import PaymentTransactionInterfaceFactory
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistory import OrderHistory
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderInterface import OrderInterface
        from ab.org.allbinary.business.user.commerce.money.payment.Payment import Payment
        from ab.org.allbinary.business.user.commerce.money.payment.types.TenderTypeFactory import TenderTypeFactory
        from ab.org.allbinary.business.user.commerce.money.payment.types.TransactionTypeFactory import TransactionTypeFactory
        from ab.org.allbinary.data.tables.user.commerce.inventory.order.OrderHistoryEntityFactory import OrderHistoryEntityFactory
        from ab.org.allbinary.data.tables.user.commerce.inventory.order.OrderHistoryEntityInterface import OrderHistoryEntityInterface
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            httpTransformInfoInterface = transformInfoInterface
            pageContext = httpTransformInfoInterface.getPageContext()
            httpServletRequest = pageContext.getRequest()
            command = httpServletRequest.getParameter(GLOBALS2.ADMINCOMMAND)
            if command is not None and java_compare_to(command, GLOBALS2.AUTHORIZEFORMEVALBODYONERROR) == 0:
                return self.generateFromTestData(transformInfoInterface)
            else:
                propertiesHashMap = httpTransformInfoInterface.getPropertiesHashMap()
                weblisketSession = WeblisketSession(propertiesHashMap, pageContext)
                storeFrontInterface = StoreFrontFactory.getInstance(weblisketSession.getStoreName())
                order = weblisketSession.getOrder()
                orderId = order.getId()
                orderHistoryEntityInterface = OrderHistoryEntityFactory.getInstance()
                orderReview = orderHistoryEntityInterface.getOrder(orderId)
                orderPaymentInfo = orderReview.getPaymentInfo()
                orderPaymentInfo.setTransactionType(unicode(TransactionTypeFactory.getInstance().SALE))
                orderPaymentInfo.setTenderType(unicode(TenderTypeFactory.getInstance().CREDITCARD))
                orderReview.setPaymentInfo(orderPaymentInfo)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PAYMENT):
                    self.logUtil.putF(orderReview.getId(), self, "getPaymentTransactionInterface()")
                paymentTransactionInterface = PaymentTransactionInterfaceFactory.getInstance().getInstance(orderReview)
                return paymentTransactionInterface
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PAYMENTERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "getPaymentTransactionInterface()", e)
            raise e

    def getInstance(self=None, *args):
        if self is None and not args: return PaymentTransactionInterfaceRequestFactory.getInstance_j0()
        implementation = PaymentTransactionInterfaceRequestFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, PaymentTransactionInterfaceRequestFactory)(*args)
        return super(PaymentTransactionInterfaceRequestFactory, self).getInstance(*args)
    

    # throws Exception
    @java_hints(transformInfoInterface="TransformInfoInterface")
    def generateFromTestData(self, transformInfoInterface):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionInterfaceFactory import PaymentTransactionInterfaceFactory
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        from ab.org.allbinary.business.user.commerce.inventory.basket.Basket import Basket
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistory import OrderHistory
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        from ab.org.allbinary.business.user.commerce.money.payment.Payment import Payment
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayData import PaymentGatewayData
        from ab.org.allbinary.data.generator.OrderIdGenerator import OrderIdGenerator
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            httpTransformInfoInterface = transformInfoInterface
            propertiesHashMap = httpTransformInfoInterface.getPropertiesHashMap()
            pageContext = httpTransformInfoInterface.getPageContext()
            weblisketSession = WeblisketSession(propertiesHashMap, pageContext)
            storeFrontInterface = StoreFrontFactory.getInstance(weblisketSession.getStoreName())
            httpServletRequest = pageContext.getRequest()
            gatewayName = weblisketSession.getPaymentMethod()
            if StringValidationUtil.getInstance().isEmpty(gatewayName):
                gatewayName = httpServletRequest.getParameter(unicode(PaymentGatewayData.NAME))
            transactionType = httpServletRequest.getParameter(PaymentData.TRANSACTIONTYPE)
            tenderType = httpServletRequest.getParameter(PaymentData.TENDERTYPE)
            payment = Payment()
            payment.setTransactionType(transactionType)
            payment.setTenderType(tenderType)
            orderReview = OrderHistory(Basket())
            orderReview.setStoreName(storeFrontInterface.getName())
            orderReview.setPaymentMethod(gatewayName)
            orderReview.setUserName("testing")
            orderId = httpServletRequest.getParameter("orderNumber")
            if orderId is None or java_compare_to(orderId, StringUtil.getInstance().EMPTY_STRING) == 0:
                orderId = OrderIdGenerator().getNext()
                orderReview.setId(orderId)
                account = httpServletRequest.getParameter("account")
                expirationDate = httpServletRequest.getParameter("expirationDate")
                checkNumber = httpServletRequest.getParameter("checkNumber")
                driversLicense = httpServletRequest.getParameter("driversLicense")
                magneticInkCheckReader = httpServletRequest.getParameter("magneticInkCheckReader")
                aba = httpServletRequest.getParameter("aba")
                accountType = httpServletRequest.getParameter("accountType")
                name = httpServletRequest.getParameter("name")
                payment.setName(name)
                payment.setNumber(account)
                payment.setExpiration(expirationDate)
                payment.setCheckNumber(checkNumber)
                payment.setDriversLicense(driversLicense)
                payment.setMagneticInkCheckReader(magneticInkCheckReader)
                payment.setAba(aba)
                payment.setAccountType(accountType)
                street = httpServletRequest.getParameter("street")
                city = httpServletRequest.getParameter("city")
                state = httpServletRequest.getParameter("state")
                zip = httpServletRequest.getParameter("zip")
                streetAddress = StreetAddress()
                streetAddress.setName(name)
                streetAddress.setStreet(street)
                streetAddress.setCity(city)
                streetAddress.setState(state)
                streetAddress.setCode(zip)
                email = httpServletRequest.getParameter("email")
                amount = httpServletRequest.getParameter("amount")
                orderReview.setTotal(Money(amount))
                orderReview.setBillingAddress(streetAddress)
            else:
                orderReview.setId(orderId)
            orderReview.setPaymentInfo(payment)
            paymentTransactionInterface = PaymentTransactionInterfaceFactory.getInstance().getInstance(orderReview)
            return paymentTransactionInterface
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PAYMENTERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "generatePaymentTransactionInterfaceFromTestData()", e)
            raise e
# from java.util.HashMap import HashMap
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.address.StreetAddress import StreetAddress
# from org.allbinary.business.user.commerce.inventory.basket.Basket import Basket
# from org.allbinary.business.user.commerce.inventory.order.OrderHistory import OrderHistory
# from org.allbinary.business.user.commerce.inventory.order.OrderInterface import OrderInterface
# from org.allbinary.business.user.commerce.money.Money import Money
# from org.allbinary.business.user.commerce.money.payment.Payment import Payment
# from org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
# from org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayData import PaymentGatewayData
# from org.allbinary.business.user.commerce.money.payment.types.TenderTypeFactory import TenderTypeFactory
# from org.allbinary.business.user.commerce.money.payment.types.TransactionTypeFactory import TransactionTypeFactory
# from org.allbinary.data.generator.OrderIdGenerator import OrderIdGenerator
# from org.allbinary.data.tables.user.commerce.inventory.order.OrderHistoryEntityFactory import OrderHistoryEntityFactory
# from org.allbinary.data.tables.user.commerce.inventory.order.OrderHistoryEntityInterface import OrderHistoryEntityInterface
# from org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.globals.GLOBALS2 import GLOBALS2
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _PaymentTransactionInterfaceRequestFactory_instance():
    return PaymentTransactionInterfaceRequestFactory()

lazy_static(PaymentTransactionInterfaceRequestFactory, "instance", _PaymentTransactionInterfaceRequestFactory_instance)

