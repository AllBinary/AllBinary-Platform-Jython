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
# package org.allbinary.business.user.commerce.money

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int


class Money(object):

    def _init_fields(self):
        if "units" not in vars(self): self.units = None
        self.DEFAULT_CURRENCY = "USD"

    def __init__(self, *args):
        if len(args) == 1:
            Money.__jconstructor1(self, *args)
        elif len(args) == 0:
            Money._constructor0(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "Money" for base in type(args[0]).__mro__)):
            Money._constructor1_1(self, *args)
        elif True and (args[0] is None or isinstance(args[0], basestring)):
            Money._constructor1_2(self, *args)
        else:
            Money._constructor1_3(self, *args)
    

    @java_hints(money="Money")
    def _constructor1_1(self, money):
        Money._init_fields(self)
        self.units = int(money.getUnits())
    

    def _constructor0(self):
        Money._init_fields(self)
        self.units = int(0)
    

    @java_hints(usDollarStr="str")
    def _constructor1_2(self, usDollarStr):
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        Money._init_fields(self)
        if usDollarStr is not None and StringValidationUtil.getInstance().isNumber(usDollarStr):
            self.units = int(self.convertUsdToUnits(usDollarStr))
    

    @java_hints(units="long")
    def _constructor1_3(self, units):
        Money._init_fields(self)
        self.units = int(units)
    

    def isValid(self):
        if self.units is not None and int(self.units) > 0 and int(self.units) < 9223372036854775807:
            return True
        else:
            return False
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(moreMoney="Money")
    def add_j1_1(self, moreMoney):
        (getattr(self, "add_j1_2", self.add) if type(self).__name__ == "Money" else self.add)(unicode(moreMoney))
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(usDollarStr="str")
    def add_j1_2(self, usDollarStr):
        self.units = int((_jw if [_jw for _jw in (int(self.units) + self.convertUsdToUnits(usDollarStr),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000))

    def add(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "Money" for base in type(args[0]).__mro__)):
            return Money.__dict__["add_j1_1"].__get__(self, Money)(*args)
        if len(args) == 1:
            return Money.__dict__["add_j1_2"].__get__(self, Money)(*args)
        implementation = Money.__dict__.get("add_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, Money)(*args)
        return super(Money, self).add(*args)
    

    @java_hints(usDollarStr="str")
    def subtract(self, usDollarStr):
        self.units = int((_jw if [_jw for _jw in (int(self.units) - self.convertUsdToUnits(usDollarStr),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000))
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(multiplier="float")
    def multiply_j1_1(self, multiplier):
        self.units = int(int(float(float(int(self.units)) * float(multiplier))))
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(multiplier="int")
    def multiply_j1_2(self, multiplier):
        self.units = int((_jw if [_jw for _jw in (int(self.units) * multiplier,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000))

    def multiply(self, *args):
        if len(args) == 1 and True and not isinstance(args[0], (basestring, list, int, long, float)):
            return Money.__dict__["multiply_j1_1"].__get__(self, Money)(*args)
        if len(args) == 1:
            return Money.__dict__["multiply_j1_2"].__get__(self, Money)(*args)
        implementation = Money.__dict__.get("multiply_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, Money)(*args)
        return super(Money, self).multiply(*args)
    

    @java_hints(currency="str")
    def convertUnitsTo(self, currency):
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        stringBuffer = StringMaker()
        if java_compare_to(currency, self.DEFAULT_CURRENCY) == 0:
            dollar = java_ldiv(int(self.units), 100)
            cents = (_jw if [_jw for _jw in (int(self.units) - (dollar * 100),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
            stringBuffer.append(unicode(int(dollar)))
            stringBuffer.append(AbPathData.getInstance().EXTENSION_SEP)
            if cents < 10:
                stringBuffer.append(CommonPhoneStrings.getInstance().ZERO)
            stringBuffer.append(unicode(int(cents)))
        return unicode(stringBuffer)
    

    @java_hints(usDollarStr="str")
    def convertUsdToUnits(self, usDollarStr):
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        localUnit = 0
        index = usDollarStr.find(AbPathData.getInstance().EXTENSION_SEP)
        stringUtil = StringUtil.getInstance()
        dollarStr = stringUtil.EMPTY_STRING
        centsStr = stringUtil.EMPTY_STRING
        if index < 1:
            dollarStr = java_new_string(usDollarStr)
            centsStr = "00"
        else:
            dollarStr = java_new_string(java_substring(usDollarStr, 0, index))
            centsStr = java_new_string(java_substring(usDollarStr, (_jw if [_jw for _jw in (index + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
        localUnit = int(int((_jw if [_jw for _jw in (int(int(dollarStr)) * 100,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)))
        localUnit = (_jw if [_jw for _jw in (localUnit + int(int(centsStr)),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
        return localUnit
    

    def getUnits(self):
        return int(self.units)
    

    def getUnitsLong(self):
        return self.units
    

    def toString(self):
        return java_new_string(self.convertUnitsTo(self.DEFAULT_CURRENCY))

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings


