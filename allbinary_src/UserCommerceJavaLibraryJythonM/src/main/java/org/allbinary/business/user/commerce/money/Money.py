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

from ab.java.lang.JavaRuntimeStatic import java_divide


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
    

    def _constructor1_1(self, money):
        Money._init_fields(self)
        self.units = int(money.getUnits())
    

    def _constructor0(self):
        Money._init_fields(self)
        self.units = int(0)
    

    def _constructor1_2(self, usDollarStr):
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        Money._init_fields(self)
        if usDollarStr is not None and StringValidationUtil.getInstance().isNumber(usDollarStr):
            self.units = int(self.convertUsdToUnits(usDollarStr))
    

    def _constructor1_3(self, units):
        Money._init_fields(self)
        self.units = int(units)
    

    def isValid(self):
        if self.units is not None and int(self.units) > 0 and int(self.units) < 9223372036854775807:
            return True
        else:
            return False
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def add_j1_1(self, moreMoney):
        self.add(unicode(moreMoney))
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def add_j1_2(self, usDollarStr):
        self.units = int(int(self.units) + self.convertUsdToUnits(usDollarStr))

    def add(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "Money" for base in type(args[0]).__mro__)):
            return Money.__dict__["add_j1_1"].__get__(self, Money)(*args)
        if len(args) == 1:
            return Money.__dict__["add_j1_2"].__get__(self, Money)(*args)
        implementation = Money.__dict__.get("add_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, Money)(*args)
        return super(Money, self).add(*args)
    

    def subtract(self, usDollarStr):
        self.units = int(int(self.units) - self.convertUsdToUnits(usDollarStr))
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def multiply_j1_1(self, multiplier):
        self.units = int(int(float(int(self.units) * float(multiplier))))
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def multiply_j1_2(self, multiplier):
        self.units = int(int(self.units) * multiplier)

    def multiply(self, *args):
        if len(args) == 1 and True and not isinstance(args[0], (basestring, list, int, long, float)):
            return Money.__dict__["multiply_j1_1"].__get__(self, Money)(*args)
        if len(args) == 1:
            return Money.__dict__["multiply_j1_2"].__get__(self, Money)(*args)
        implementation = Money.__dict__.get("multiply_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, Money)(*args)
        return super(Money, self).multiply(*args)
    

    def convertUnitsTo(self, currency):
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        stringBuffer = StringMaker()
        if ((currency > self.DEFAULT_CURRENCY) - (currency < self.DEFAULT_CURRENCY)) == 0:
            dollar = java_divide(int(self.units), 100)
            cents = int(self.units) - (dollar * 100)
            stringBuffer.append(unicode(int(dollar)))
            stringBuffer.append(AbPathData.getInstance().EXTENSION_SEP)
            if cents < 10:
                stringBuffer.append(CommonPhoneStrings.getInstance().ZERO)
            stringBuffer.append(unicode(int(cents)))
        return unicode(stringBuffer)
    

    def convertUsdToUnits(self, usDollarStr):
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        localUnit = 0
        index = usDollarStr.find(AbPathData.getInstance().EXTENSION_SEP)
        stringUtil = StringUtil.getInstance()
        dollarStr = stringUtil.EMPTY_STRING
        centsStr = stringUtil.EMPTY_STRING
        if index < 1:
            dollarStr = unicode(usDollarStr)
            centsStr = "00"
        else:
            dollarStr = unicode(usDollarStr[0:index])
            centsStr = unicode(usDollarStr[index + 1:])
        localUnit = int(int(int(int(dollarStr)) * 100))
        localUnit += int(int(centsStr))
        return localUnit
    

    def getUnits(self):
        return int(self.units)
    

    def getUnitsLong(self):
        return self.units
    

    def toString(self):
        return unicode(self.convertUnitsTo(self.DEFAULT_CURRENCY))

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings


