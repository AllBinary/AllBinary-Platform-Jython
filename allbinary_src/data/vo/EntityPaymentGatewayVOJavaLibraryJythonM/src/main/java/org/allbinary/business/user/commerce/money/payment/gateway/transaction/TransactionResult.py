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
from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.TransactionResultInterface import TransactionResultInterface


class TransactionResult(TransactionResultInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "keyValuePairs" not in vars(self): self.keyValuePairs = None
        if "result" not in vars(self): self.result = None

    def __init__(self, *args):
        if len(args) == 1:
            TransactionResult.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or isinstance(args[0], basestring)):
            TransactionResult._constructor1_1(self, *args)
        else:
            TransactionResult._constructor1_2(self, *args)
    

    @java_hints(result="str")
    def _constructor1_1(self, result):
        from ab.org.allbinary.logic.string.tokens.Tokenizer import Tokenizer
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        TransactionResult._init_fields(self)
        try:
            self.result = result
            tokenizer = Tokenizer(CommonSeps.getInstance().AMPERSAND)
            tokens = tokenizer.getTokensFromString(result, BasicArrayListD())
            tokenizer2 = Tokenizer(CommonSeps.getInstance().EQUALS)
            hashtable = tokenizer2.getTokens(tokens)
            self.keyValuePairs.putAll(hashtable)
        except Exception as e:
            exceptionMessage = "TransactionResult Constructor Failed"
            self.logUtil.putF(exceptionMessage, self, self.commonStrings.CONSTRUCTOR)
    

    @java_hints(keyValuePairs="HashMap")
    def _constructor1_2(self, keyValuePairs):
        from ab.java.util.HashMap import HashMap
        TransactionResult._init_fields(self)
        keyValuePairs = keyValuePairs
        self.result = "Needs to have the hashmap converted to string for other constructor"
    

    def toString(self):
        return self.result

    def __str__(self):
        return self.toString()
    

    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        return self.keyValuePairs
    

    def getAllPossibleKeys(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        paymentTransactionKeysFactory = PaymentTransactionKeysFactory.getInstance()
        verisignResponseKeys = BasicArrayListD()
        verisignResponseKeys.add(unicode(paymentTransactionKeysFactory.RESULT))
        verisignResponseKeys.add(unicode(paymentTransactionKeysFactory.PNREF))
        verisignResponseKeys.add(unicode(paymentTransactionKeysFactory.RESPMSG))
        verisignResponseKeys.add(unicode(paymentTransactionKeysFactory.AUTHCODE))
        verisignResponseKeys.add(unicode(paymentTransactionKeysFactory.AVSADDR))
        verisignResponseKeys.add(unicode(paymentTransactionKeysFactory.AVSZIP))
        verisignResponseKeys.add(unicode(paymentTransactionKeysFactory.ORIGRESULT))
        verisignResponseKeys.add(unicode(paymentTransactionKeysFactory.STATUS))
        verisignResponseKeys.add(unicode(paymentTransactionKeysFactory.FRAUDCODE))
        verisignResponseKeys.add(unicode(paymentTransactionKeysFactory.FRAUDMSG))
        verisignResponseKeys.add(unicode(paymentTransactionKeysFactory.ERRCODE))
        verisignResponseKeys.add(unicode(paymentTransactionKeysFactory.SCORE))
        verisignResponseKeys.add(unicode(paymentTransactionKeysFactory.REASON1))
        verisignResponseKeys.add(unicode(paymentTransactionKeysFactory.REASON2))
        verisignResponseKeys.add(unicode(paymentTransactionKeysFactory.REASON3))
        verisignResponseKeys.add(unicode(paymentTransactionKeysFactory.EXCEPTION1))
        verisignResponseKeys.add(unicode(paymentTransactionKeysFactory.EXCEPTION2))
        verisignResponseKeys.add(unicode(paymentTransactionKeysFactory.EXCEPTION3))
        verisignResponseKeys.add(unicode(paymentTransactionKeysFactory.EXCEPTION4))
        verisignResponseKeys.add(unicode(paymentTransactionKeysFactory.EXCEPTION5))
        verisignResponseKeys.add(unicode(paymentTransactionKeysFactory.EXCEPTION6))
        verisignResponseKeys.add(unicode(paymentTransactionKeysFactory.EXCEPTION7))
        return verisignResponseKeys
    

    def getValues(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        keyVector = self.getAllPossibleKeys()
        valueVector = BasicArrayListD()
        size = keyVector.size()
        for i in range(0, size):
            key = keyVector.get(i)
            if self.keyValuePairs.containsKey(key):
                valueVector.add(self.keyValuePairs.get(key))
            else:
                stringUtil = StringUtil.getInstance()
                valueVector.add(stringUtil.EMPTY_STRING)
        return valueVector
    

    def getPnRef(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        return self.keyValuePairs.get(unicode(PaymentTransactionKeysFactory.getInstance().PNREF))
    

    def getRespMsg(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        return self.keyValuePairs.get(unicode(PaymentTransactionKeysFactory.getInstance().RESPMSG))
    

    def getResult(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        return self.keyValuePairs.get(unicode(PaymentTransactionKeysFactory.getInstance().RESULT))
    

    def getScore(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        return self.keyValuePairs.get(unicode(PaymentTransactionKeysFactory.getInstance().SCORE))
    

    def getStatus(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        return self.keyValuePairs.get(unicode(PaymentTransactionKeysFactory.getInstance().STATUS))
    

    def getFraudCode(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        return self.keyValuePairs.get(unicode(PaymentTransactionKeysFactory.getInstance().FRAUDCODE))
    

    def getFraudMsg(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        return self.keyValuePairs.get(unicode(PaymentTransactionKeysFactory.getInstance().FRAUDMSG))
    

    def getOrigResult(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        return self.keyValuePairs.get(unicode(PaymentTransactionKeysFactory.getInstance().ORIGRESULT))
    

    def getAvsAddr(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        return self.keyValuePairs.get(unicode(PaymentTransactionKeysFactory.getInstance().AVSADDR))
    

    def getAvsZip(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        return self.keyValuePairs.get(unicode(PaymentTransactionKeysFactory.getInstance().AVSZIP))
    

    def getErrCode(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        return self.keyValuePairs.get(unicode(PaymentTransactionKeysFactory.getInstance().ERRCODE))
    

    def getException1(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        return self.keyValuePairs.get(unicode(PaymentTransactionKeysFactory.getInstance().EXCEPTION1))
    

    def getException2(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        return self.keyValuePairs.get(unicode(PaymentTransactionKeysFactory.getInstance().EXCEPTION2))
    

    def getException3(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        return self.keyValuePairs.get(unicode(PaymentTransactionKeysFactory.getInstance().EXCEPTION3))
    

    def getException4(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        return self.keyValuePairs.get(unicode(PaymentTransactionKeysFactory.getInstance().EXCEPTION4))
    

    def getException5(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        return self.keyValuePairs.get(unicode(PaymentTransactionKeysFactory.getInstance().EXCEPTION5))
    

    def getException6(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        return self.keyValuePairs.get(unicode(PaymentTransactionKeysFactory.getInstance().EXCEPTION6))
    

    def getException7(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        return self.keyValuePairs.get(unicode(PaymentTransactionKeysFactory.getInstance().EXCEPTION7))
    

    def getReason1(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        return self.keyValuePairs.get(unicode(PaymentTransactionKeysFactory.getInstance().REASON1))
    

    def getReason2(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        return self.keyValuePairs.get(unicode(PaymentTransactionKeysFactory.getInstance().REASON2))
    

    def getReason3(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        return self.keyValuePairs.get(unicode(PaymentTransactionKeysFactory.getInstance().REASON3))
# from java.util.HashMap import HashMap
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.tokens.Tokenizer import Tokenizer
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


