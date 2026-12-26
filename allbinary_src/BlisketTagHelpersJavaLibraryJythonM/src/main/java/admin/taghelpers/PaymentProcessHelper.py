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
from ab.admin.taghelpers.TagHelper import TagHelper


@java_inherited_overloads
class PaymentProcessHelper(TagHelper):
    def _java_defaults(self):
        vars(self).setdefault("paymentProcessorComponent", None)

    def _init_fields(self):
        if "paymentProcessorComponent" not in vars(self): self.paymentProcessorComponent = None
    

    @java_hints(propertiesHashMap="HashMap", pageContext="PageContext")
    def __init__(self, propertiesHashMap, pageContext):
        PaymentProcessHelper._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpFactory import TransformInfoHttpFactory
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
        from ab.views.admin.payment.PaymentProcessorComponent import PaymentProcessorComponent
        super(PaymentProcessHelper, self).__init__()
        PaymentProcessHelper._init_fields(self)
        transformInfoInterface = TransformInfoHttpFactory.getInstance(propertiesHashMap, pageContext)
        self.paymentProcessorComponent = PaymentProcessorComponent(transformInfoInterface)
    

    # throws Exception
    def process(self):
        return self.paymentProcessorComponent.view()
# from java.util.HashMap import HashMap
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.logic.visual.transform.info.TransformInfoHttpFactory import TransformInfoHttpFactory
# from org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
# from views.admin.payment.PaymentProcessorComponent import PaymentProcessorComponent


