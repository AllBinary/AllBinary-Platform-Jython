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
# package org.allbinary.business.user.commerce.inventory.item

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class ItemFactoryUnused(object):
    

    def __init__(self):
        pass
    

    # throws MoneyException
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    @java_hints(hashMap="HashMap")
    def getInstance_j1_1(hashMap):
        from ab.org.allbinary.business.user.commerce.inventory.item.Item import Item
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.commerce.money.MoneyException import MoneyException
        from ab.org.allbinary.data.tables.TableMappingInterface import TableMappingInterface
        return Item(hashMap)
    

    # throws Exception, MoneyException
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    @java_hints(request="HttpServletRequest")
    def getInstance_j1_2(request):
        from ab.org.allbinary.business.user.commerce.inventory.item.Item import Item
        from ab.org.allbinary.business.user.commerce.money.MoneyException import MoneyException
        from ab.org.allbinary.data.tables.TableMappingInterface import TableMappingInterface
        from ab.org.allbinary.logic.communication.http.request.RequestParams import RequestParams
        return Item(RequestParams(request).toHashMap())

    @staticmethod
    def getInstance(*args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "HashMap" for base in type(args[0]).__mro__)):
            return ItemFactoryUnused.getInstance_j1_1(*args)
        if len(args) == 1:
            return ItemFactoryUnused.getInstance_j1_2(*args)
        return getattr(ItemFactoryUnused, "getInstance_j" + unicode(len(args)))(*args)
# from java.util.HashMap import HashMap
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from org.allbinary.business.user.commerce.money.MoneyException import MoneyException
# from org.allbinary.data.tables.TableMappingInterface import TableMappingInterface
# from org.allbinary.logic.communication.http.request.RequestParams import RequestParams


