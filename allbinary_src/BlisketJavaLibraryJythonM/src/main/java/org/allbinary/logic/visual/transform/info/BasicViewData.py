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
# package org.allbinary.logic.visual.transform.info

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class BasicViewData(object):
    instance = None

    def _init_fields(self):
        self.GENERICDIR = "generic/"
        self.USERDIR = (self.GENERICDIR if self.GENERICDIR is not None else "null") + "user/"
        self.ADDRESSDIR = (self.USERDIR if self.USERDIR is not None else "null") + "address/"
        self.BILLINGADDRESSDIR = (self.ADDRESSDIR if self.ADDRESSDIR is not None else "null") + "billing/"
        self.SHIPPINGADDRESSDIR = (self.ADDRESSDIR if self.ADDRESSDIR is not None else "null") + "shipping/"
        self.COMMERCEDIR = (self.USERDIR if self.USERDIR is not None else "null") + "commerce/"
        self.INVENTORYDIR = (self.COMMERCEDIR if self.COMMERCEDIR is not None else "null") + "inventory/"
        self.BASKETDIR = (self.INVENTORYDIR if self.INVENTORYDIR is not None else "null") + "basket/"
        self.ITEMDIR = (self.INVENTORYDIR if self.INVENTORYDIR is not None else "null") + "item/"
        self.MONEYDIR = (self.COMMERCEDIR if self.COMMERCEDIR is not None else "null") + "money/"
        self.SHIPPINGDIR = (self.COMMERCEDIR if self.COMMERCEDIR is not None else "null") + "shipping/"
        self.ORDERDIR = (self.INVENTORYDIR if self.INVENTORYDIR is not None else "null") + "order/"
        self.ORDEREMAILDIR = (self.ORDERDIR if self.ORDERDIR is not None else "null") + "email/"
        self.ORDERHISTORYDIR = (self.ORDERDIR if self.ORDERDIR is not None else "null") + "history/"
        self.ORDERREVIEWDIR = (self.ORDERDIR if self.ORDERDIR is not None else "null") + "review/"
        self.PAYMENTDIR = (self.MONEYDIR if self.MONEYDIR is not None else "null") + "payment/"
        self.GENERATIONDIR = (self.GENERICDIR if self.GENERICDIR is not None else "null") + "generation/"
        self.PRODUCTSDIR = (self.GENERICDIR if self.GENERICDIR is not None else "null") + "products/"
        self.IGNOREXMLXSL = (self.GENERICDIR if self.GENERICDIR is not None else "null") + "ignoreXmlView.xsl"
        self.REVIEWORDERVIEWXSL = (self.ORDERREVIEWDIR if self.ORDERREVIEWDIR is not None else "null") + "reviewOrderView.xsl"
        self.ORDERVIEWXSL = self.REVIEWORDERVIEWXSL
        self.INVENTORYXSL = (self.INVENTORYDIR if self.INVENTORYDIR is not None else "null") + "inventory.xsl"
        self.BASKETXSL = (self.BASKETDIR if self.BASKETDIR is not None else "null") + "basket.xsl"
        self.CHECKOUTBASKETXSL = (self.BASKETDIR if self.BASKETDIR is not None else "null") + "staticBasket.xsl"
        self.MINIBASKETXSL = (self.BASKETDIR if self.BASKETDIR is not None else "null") + "miniBasket.xsl"
        self.BILLINGADDRESSCHANGEFORMXSL = (self.BILLINGADDRESSDIR if self.BILLINGADDRESSDIR is not None else "null") + "billingAddressChangeForm.xsl"
        self.BILLINGADDRESSINPUTFORMXSL = (self.BILLINGADDRESSDIR if self.BILLINGADDRESSDIR is not None else "null") + "billingAddressInputForm.xsl"
        self.BILLINGADDRESSVIEWXSL = (self.BILLINGADDRESSDIR if self.BILLINGADDRESSDIR is not None else "null") + "billingAddressView.xsl"
        self.SHIPPINGADDRESSCHANGEFORMXSL = (self.SHIPPINGADDRESSDIR if self.SHIPPINGADDRESSDIR is not None else "null") + "shippingAddressChangeForm.xsl"
        self.SHIPPINGADDRESSINPUTFORMXSL = (self.SHIPPINGADDRESSDIR if self.SHIPPINGADDRESSDIR is not None else "null") + "shippingAddressInputForm.xsl"
        self.SHIPPINGADDRESSVIEWXSL = (self.SHIPPINGADDRESSDIR if self.SHIPPINGADDRESSDIR is not None else "null") + "shippingAddressView.xsl"
        self.NEWTAXADDRESSXSL = (self.SHIPPINGADDRESSDIR if self.SHIPPINGADDRESSDIR is not None else "null") + "newTaxAddressView.xsl"
        self.EDITTAXADDRESSXSL = (self.SHIPPINGADDRESSDIR if self.SHIPPINGADDRESSDIR is not None else "null") + "editTaxAddressView.xsl"
        self.SHIPPINGMETHODSXSL = (self.SHIPPINGDIR if self.SHIPPINGDIR is not None else "null") + "shippingMethods.xsl"
        self.ORDERCUSTOMEREMAILVIEWXSL = (self.ORDEREMAILDIR if self.ORDEREMAILDIR is not None else "null") + "orderCustomerEmailView.xsl"
        self.ORDERMANAGEREMAILVIEWXSL = (self.ORDEREMAILDIR if self.ORDEREMAILDIR is not None else "null") + "orderManagerEmailView.xsl"
        self.EDITCUSTOMERXSL = (self.USERDIR if self.USERDIR is not None else "null") + "editCustomerInputForm.xsl"
        self.ORDERHISTORYXSL = (self.ORDERHISTORYDIR if self.ORDERHISTORYDIR is not None else "null") + "orderHistory.xsl"
        self.PAYMENTVIEWXSL = (self.PAYMENTDIR if self.PAYMENTDIR is not None else "null") + "paymentView.xsl"
        self.SUMMARYXSL = (self.ITEMDIR if self.ITEMDIR is not None else "null") + "summary/summary.xsl"
        self.PAYMENTGATEWAYOPTIONSXSL = (self.PAYMENTDIR if self.PAYMENTDIR is not None else "null") + "paymentGatewayOptions.xsl"
        self.MAKEPAYMENTVIEWXSL = (self.PAYMENTDIR if self.PAYMENTDIR is not None else "null") + "invoice/" + "makePayment.xsl"
    

    @staticmethod
    def getInstance():
        return BasicViewData.instance
    

    def __init__(self):
        BasicViewData._init_fields(self)


def _BasicViewData_instance():
    return BasicViewData()

lazy_static(BasicViewData, "instance", _BasicViewData_instance)

