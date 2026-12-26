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
# package org.allbinary.business.user.commerce.money.payment.gateway.processor

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PaymentProcessorInterfaceFactory(object):
    instance = None
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.thread.SynchObject import SynchObject
        self.lockObject = SynchObject()
        self.logUtil = LogUtil.getInstance()
    

    @staticmethod
    def getInstance_j0():
        return PaymentProcessorInterfaceFactory.instance
    

    def __init__(self):
        PaymentProcessorInterfaceFactory._init_fields(self)
    

    # throws Exception
    @java_hints(transformInfoInterface="TransformInfoInterface")
    def getInstance_j1(self, transformInfoInterface):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionInterface import PaymentTransactionInterface
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionInterfaceRequestFactory import PaymentTransactionInterfaceRequestFactory
        from ab.org.allbinary.business.user.commerce.money.payment.types.PaymentType import PaymentType
        from ab.org.allbinary.business.user.commerce.money.payment.types.PaymentTypeUtil import PaymentTypeUtil
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        with java_monitor(self.lockObject):
            try:
                paymentTransactionInterface = PaymentTransactionInterfaceRequestFactory.getInstance().getInstance(transformInfoInterface)
                gatewayName = paymentTransactionInterface.getOrderHistory().getPaymentMethod()
                if not (StringValidationUtil.getInstance().isEmpty(gatewayName)):
                    paymentType = PaymentTypeUtil.getInstance().get(gatewayName)
                    paymentProcessorInterfaceFactoryInterface = paymentType.getPaymentProcessorInterfaceFactoryInterface()
                    return paymentProcessorInterfaceFactoryInterface.getInstance(transformInfoInterface, paymentTransactionInterface)
                raise Exception("Error Getting PaymentProcessorInterface")
            except Exception as e:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PAYMENTERROR):
                    commonStrings = CommonStrings.getInstance()
                    self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.GET_INSTANCE, e)
                raise e

    def getInstance(self=None, *args):
        if self is None and not args: return PaymentProcessorInterfaceFactory.getInstance_j0()
        implementation = PaymentProcessorInterfaceFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, PaymentProcessorInterfaceFactory)(*args)
        return super(PaymentProcessorInterfaceFactory, self).getInstance(*args)
# from org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionInterface import PaymentTransactionInterface
# from org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionInterfaceRequestFactory import PaymentTransactionInterfaceRequestFactory
# from org.allbinary.business.user.commerce.money.payment.types.PaymentType import PaymentType
# from org.allbinary.business.user.commerce.money.payment.types.PaymentTypeUtil import PaymentTypeUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
# from org.allbinary.thread.SynchObject import SynchObject


def _PaymentProcessorInterfaceFactory_instance():
    return PaymentProcessorInterfaceFactory()

lazy_static(PaymentProcessorInterfaceFactory, "instance", _PaymentProcessorInterfaceFactory_instance)

