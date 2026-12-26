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
# package org.allbinary.logic.control.validate

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.logic.control.validate.ValidatorBaseInterface import ValidatorBaseInterface


class ValidatorBase(ValidatorBaseInterface):
    instance = None
    

    @staticmethod
    def getInstance():
        return ValidatorBase.instance
    

    def __init__(self):
        pass
    

    def isValid(self):
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        return BooleanFactory.getInstance().TRUE
    

    def validationInfo(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().EMPTY_STRING
    

    def toHashtable(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        return StdUtil.getInstance().NULL_TABLE
    

    def toList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        return BasicArrayListUtil.getInstance().getImmutableInstance()
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
# from org.allbinary.util.ABHashtable import ABHashtable


def _ValidatorBase_instance():
    return ValidatorBase()

lazy_static(ValidatorBase, "instance", _ValidatorBase_instance)

