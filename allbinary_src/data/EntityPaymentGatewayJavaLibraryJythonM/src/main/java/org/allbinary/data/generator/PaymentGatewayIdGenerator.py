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
# package org.allbinary.data.generator

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.data.generator.UniqueIdGenerator import UniqueIdGenerator


@java_inherited_overloads
class PaymentGatewayIdGenerator(UniqueIdGenerator):
    def _java_defaults(self):
        vars(self).setdefault("IDFILE", None)

    def _init_fields(self):
        self.IDFILE = "paymentgatewayId"
    

    def __init__(self):
        PaymentGatewayIdGenerator._java_defaults(self)
        from ab.org.allbinary.data.generator.UniqueIdGenerator import UniqueIdGenerator
        from ab.org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        super(PaymentGatewayIdGenerator, self).__init__()
        PaymentGatewayIdGenerator._init_fields(self)
        stringBuffer = StringMaker()
        stringBuffer.append(URLGLOBALS.getMainPath())
        stringBuffer.append(PATH_GLOBALS.getInstance().INIT_PATH)
        stringBuffer.append(self.IDFILE)
        stringBuffer.append(UniqueIdGenerator.EXT)
        java_super_call(super(PaymentGatewayIdGenerator, self), "setFile", unicode(stringBuffer), self.IDFILE)
# from org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.string.StringMaker import StringMaker


