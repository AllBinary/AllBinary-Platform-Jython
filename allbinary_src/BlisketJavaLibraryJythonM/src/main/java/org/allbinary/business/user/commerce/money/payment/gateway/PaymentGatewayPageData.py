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
# package org.allbinary.business.user.commerce.money.payment.gateway

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PaymentGatewayPageData(object):
    EXTENSION = ".jsp"
    NAME = None
    FORWARDMAKEPAYMENT = "MakePayment.jsp"
    PAYMENTOPTIONS = None
    STARTCHECKOUT = None

    def _init_fields(self):
        if "MAKEPAYMENT" not in vars(self): self.MAKEPAYMENT = None
        if "CHECKOUT" not in vars(self): self.CHECKOUT = None
        if "SHIPPING" not in vars(self): self.SHIPPING = None
        if "SHIPPINGADDRESS" not in vars(self): self.SHIPPINGADDRESS = None
        if "SHIPPINGADDRESSACTION" not in vars(self): self.SHIPPINGADDRESSACTION = None
        if "BILLINGADDRESS" not in vars(self): self.BILLINGADDRESS = None
        if "PAYMENT" not in vars(self): self.PAYMENT = None
        if "AUTHORIZE" not in vars(self): self.AUTHORIZE = None
        if "FINISH" not in vars(self): self.FINISH = None
    

    @java_hints(location="str", paymentMethod="str")
    def __init__(self, location, paymentMethod):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        PaymentGatewayPageData._init_fields(self)
        paymentMethodString = (PaymentGatewayPageData.NAME if PaymentGatewayPageData.NAME is not None else "null") + (paymentMethod if paymentMethod is not None else "null")
        stringBuffer = StringMaker()
        stringBuffer.append(location)
        stringBuffer.append("MakePayment")
        stringBuffer.append(PaymentGatewayPageData.EXTENSION)
        self.MAKEPAYMENT = unicode(stringBuffer)
        stringBuffer.delete(0, stringBuffer.length())
        stringBuffer.append(paymentMethodString)
        stringBuffer.append("Checkout")
        stringBuffer.append(PaymentGatewayPageData.EXTENSION)
        self.CHECKOUT = unicode(stringBuffer)
        stringBuffer.delete(0, stringBuffer.length())
        stringBuffer.append(paymentMethodString)
        stringBuffer.append("Shipping")
        stringBuffer.append(PaymentGatewayPageData.EXTENSION)
        self.SHIPPING = unicode(stringBuffer)
        stringBuffer.delete(0, stringBuffer.length())
        stringBuffer.append(paymentMethodString)
        stringBuffer.append("ShippingAddress")
        stringBuffer.append(PaymentGatewayPageData.EXTENSION)
        self.SHIPPINGADDRESS = unicode(stringBuffer)
        stringBuffer.delete(0, stringBuffer.length())
        stringBuffer.append(paymentMethodString)
        stringBuffer.append("ShippingAddressAction")
        stringBuffer.append(PaymentGatewayPageData.EXTENSION)
        self.SHIPPINGADDRESSACTION = unicode(stringBuffer)
        stringBuffer.delete(0, stringBuffer.length())
        stringBuffer.append(paymentMethodString)
        stringBuffer.append("BillingAddress")
        stringBuffer.append(PaymentGatewayPageData.EXTENSION)
        self.BILLINGADDRESS = unicode(stringBuffer)
        stringBuffer.delete(0, stringBuffer.length())
        stringBuffer.append(paymentMethodString)
        stringBuffer.append("Payment")
        stringBuffer.append(PaymentGatewayPageData.EXTENSION)
        self.PAYMENT = unicode(stringBuffer)
        stringBuffer.delete(0, stringBuffer.length())
        stringBuffer.append(paymentMethodString)
        stringBuffer.append("Authorize")
        stringBuffer.append(PaymentGatewayPageData.EXTENSION)
        self.AUTHORIZE = unicode(stringBuffer)
        stringBuffer.delete(0, stringBuffer.length())
        stringBuffer.append(paymentMethodString)
        stringBuffer.append("PaymentFinish")
        stringBuffer.append(PaymentGatewayPageData.EXTENSION)
        self.FINISH = unicode(stringBuffer)
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil


def _PaymentGatewayPageData_NAME():
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return StringUtil.getInstance().EMPTY_STRING

lazy_static(PaymentGatewayPageData, "NAME", _PaymentGatewayPageData_NAME)

def _PaymentGatewayPageData_PAYMENTOPTIONS():
    return "PaymentOptions" + (PaymentGatewayPageData.EXTENSION if PaymentGatewayPageData.EXTENSION is not None else "null")

lazy_static(PaymentGatewayPageData, "PAYMENTOPTIONS", _PaymentGatewayPageData_PAYMENTOPTIONS)

def _PaymentGatewayPageData_STARTCHECKOUT():
    return "StartCheckout" + (PaymentGatewayPageData.EXTENSION if PaymentGatewayPageData.EXTENSION is not None else "null")

lazy_static(PaymentGatewayPageData, "STARTCHECKOUT", _PaymentGatewayPageData_STARTCHECKOUT)

