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
# package views.admin.payment

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.views.business.context.modules.storefront.HttpStoreComponentView import HttpStoreComponentView


@java_inherited_overloads
class PaymentProcessorComponent(HttpStoreComponentView):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def __init__(self, transformInfoInterface):
        PaymentProcessorComponent._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(PaymentProcessorComponent, self).__init__(transformInfoInterface)
        PaymentProcessorComponent._init_fields(self)
    

    # throws Exception
    def addDomNodeInterfaces(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.processor.PaymentProcessorInterface import PaymentProcessorInterface
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.processor.PaymentProcessorInterfaceFactory import PaymentProcessorInterfaceFactory
        from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
        paymentProcessorInterface = PaymentProcessorInterfaceFactory.getInstance().getInstance(self.getTransformInfoInterface())
        paymentProcessorInterface.process()
        httpTransformInfoInterface = self.getTransformInfoInterface()
        httpTransformInfoInterface.getWeblisketSession().removeBasket()
        self.addDomNodeInterface(paymentProcessorInterface)
    

    # throws Exception
    def view(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            self.addDomNodeInterfaces()
            return java_super_call(super(PaymentProcessorComponent, self), "view")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "view()", e)
            raise e
# from org.allbinary.business.user.commerce.money.payment.gateway.processor.PaymentProcessorInterface import PaymentProcessorInterface
# from org.allbinary.business.user.commerce.money.payment.gateway.processor.PaymentProcessorInterfaceFactory import PaymentProcessorInterfaceFactory
# from org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


