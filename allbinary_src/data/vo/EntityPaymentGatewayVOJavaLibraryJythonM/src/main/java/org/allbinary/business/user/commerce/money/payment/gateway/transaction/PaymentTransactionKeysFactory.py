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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PaymentTransactionKeysFactory(object):
    instance = None

    def _init_fields(self):
        self.TRXTYPE = PaymentTransactionKeys("TRXTYPE")
        self.TENDER = PaymentTransactionKeys("TENDER")
        self.ACCT = PaymentTransactionKeys("ACCT")
        self.EXPDATE = PaymentTransactionKeys("EXPDATE")
        self.AMT = PaymentTransactionKeys("AMT")
        self.AUTHCODE = PaymentTransactionKeys("AUTHCODE")
        self.MICR = PaymentTransactionKeys("MICR")
        self.CHECKNUM = PaymentTransactionKeys("CHECKNUM")
        self.NAME = PaymentTransactionKeys("NAME")
        self.STREET = PaymentTransactionKeys("STREET")
        self.CITY = PaymentTransactionKeys("CITY")
        self.STATE = PaymentTransactionKeys("STATE")
        self.ZIP = PaymentTransactionKeys("ZIP")
        self.DL = PaymentTransactionKeys("DL")
        self.EMAIL = PaymentTransactionKeys("EMAIL")
        self.COMMENT1 = PaymentTransactionKeys("COMMENT1")
        self.COMMENT2 = PaymentTransactionKeys("COMMENT2")
        self.ORIGID = PaymentTransactionKeys("ORIGID")
        self.PONUM = PaymentTransactionKeys("PONUM")
        self.DESC = PaymentTransactionKeys("PaymentTransactionDESC")
        self.DESC1TO4 = PaymentTransactionKeys("DESC1TO4")
        self.INVNUM = PaymentTransactionKeys("INVNUM")
        self.SHIPTOZIP = PaymentTransactionKeys("SHIPTOZIP")
        self.SWIPE = PaymentTransactionKeys("SWIPE")
        self.TAXAMT = PaymentTransactionKeys("TAXAMT")
        self.COMMCARD = PaymentTransactionKeys("COMMCARD")
        self.DUTYAMT = PaymentTransactionKeys("DUTYAMT")
        self.FRIEGHTAMT = PaymentTransactionKeys("FRIEGHTAMT")
        self.ORDERDATE = PaymentTransactionKeys("ORDERDATE")
        self.TAXEXEMPT = PaymentTransactionKeys("TAXEXEMPT")
        self.COUNTRYCODE = PaymentTransactionKeys("COUNTRYCODE")
        self.CUSTCODE = PaymentTransactionKeys("CUSTCODE")
        self.CVV2 = PaymentTransactionKeys("CVV2")
        self.ABA = PaymentTransactionKeys("ABA")
        self.ACCTTYPE = PaymentTransactionKeys("ACCTTYPE")
        self.DISCOUNT = PaymentTransactionKeys("DISCOUNT")
        self.FIRSTNAME = PaymentTransactionKeys("FIRSTNAME")
        self.LASTNAME = PaymentTransactionKeys("LASNAME")
        self.SHIPFROMZIP = PaymentTransactionKeys("SHIPFROMZIP")
        self.PRENOTE = PaymentTransactionKeys("PRENOTE")
        self.CHKTYPE = PaymentTransactionKeys("CHKTYPE")
        self.DOB = PaymentTransactionKeys("DOB")
        self.PHONENUM = PaymentTransactionKeys("PHONENUM")
        self.SS = PaymentTransactionKeys("SS")
        self.COMPANYNAME = PaymentTransactionKeys("COMPANYNAME")
        self.COUNTRY = PaymentTransactionKeys("COUNTRY")
        self.FREIGHTAMT = PaymentTransactionKeys("FREIGHTAMT")
        self.SHIPTOCITY = PaymentTransactionKeys("SHIPTOCITY")
        self.SHIPTOFIRSTNAME = PaymentTransactionKeys("SHIPTOFIRSTNAME")
        self.SHIPTOLASTNAME = PaymentTransactionKeys("SHIPTOLASTNAME")
        self.SHIPTOSTATE = PaymentTransactionKeys("SHIPTOSTATE")
        self.SHIPTOSTREET = PaymentTransactionKeys("SHIPTOSTREET")
        self.SPECIAL1 = PaymentTransactionKeys("SPECIAL1")
        self.SPECIAL2 = PaymentTransactionKeys("SPECIAL2")
        self.SPECIAL3 = PaymentTransactionKeys("SPECIAL3")
        self.PARTNER = PaymentTransactionKeys("PARTNER")
        self.VENDOR = PaymentTransactionKeys("VENDOR")
        self.USER = PaymentTransactionKeys("USER")
        self.PWD = PaymentTransactionKeys("PWD")
        self.CHKNUM = PaymentTransactionKeys("CHKNUM")
        self.AVSADDR = PaymentTransactionKeys("AVSADDR")
        self.AVSZIP = PaymentTransactionKeys("AVSZIP")
        self.PNREF = PaymentTransactionKeys("PNREF")
        self.RESPMSG = PaymentTransactionKeys("RESPMSG")
        self.RESULT = PaymentTransactionKeys("RESULT")
        self.ORIGRESULT = PaymentTransactionKeys("ORIGRESULT")
        self.STATUS = PaymentTransactionKeys("STATUS")
        self.FRAUDCODE = PaymentTransactionKeys("FRAUDCODE")
        self.FRAUDMSG = PaymentTransactionKeys("FRAUDMSG")
        self.ERRCODE = PaymentTransactionKeys("ERRCODE")
        self.SCORE = PaymentTransactionKeys("SCORE")
        self.REASON1 = PaymentTransactionKeys("REASON1")
        self.REASON2 = PaymentTransactionKeys("REASON2")
        self.REASON3 = PaymentTransactionKeys("REASON3")
        self.EXCEPTION1 = PaymentTransactionKeys("EXCEPTION1")
        self.EXCEPTION2 = PaymentTransactionKeys("EXCEPTION2")
        self.EXCEPTION3 = PaymentTransactionKeys("EXCEPTION3")
        self.EXCEPTION4 = PaymentTransactionKeys("EXCEPTION4")
        self.EXCEPTION5 = PaymentTransactionKeys("EXCEPTION5")
        self.EXCEPTION6 = PaymentTransactionKeys("EXCEPTION6")
        self.EXCEPTION7 = PaymentTransactionKeys("EXCEPTION7")

    def __init__(self):
        PaymentTransactionKeysFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return PaymentTransactionKeysFactory.instance
from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeys import PaymentTransactionKeys


def _PaymentTransactionKeysFactory_instance():
    return PaymentTransactionKeysFactory()

lazy_static(PaymentTransactionKeysFactory, "instance", _PaymentTransactionKeysFactory_instance)

