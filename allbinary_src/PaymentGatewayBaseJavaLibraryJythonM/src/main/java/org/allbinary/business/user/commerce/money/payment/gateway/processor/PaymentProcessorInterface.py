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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


# Java interface
@java_inherited_overloads
class PaymentProcessorInterface(DomNodeInterface):
    

    # throws PaymentException, Exception
    def process(self):
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentException import PaymentException
        raise NotImplementedError()
# from org.allbinary.business.user.commerce.money.payment.PaymentException import PaymentException


