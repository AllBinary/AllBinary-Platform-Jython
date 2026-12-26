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
# package org.allbinary.business.init.db

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.business.init.db.DbInitInfo import DbInitInfo


@java_inherited_overloads
class HistoryDbInitInfo(DbInitInfo):
    INITFILE = "historydbinitdata.dat"

    def __init__(self, *args):
        if len(args) == 0:
            HistoryDbInitInfo._constructor0(self, *args)
        elif len(args) == 1:
            HistoryDbInitInfo._constructor1(self, *args)
    

    def _constructor0(self):
        super(HistoryDbInitInfo, self).__init__(HistoryDbInitInfo.INITFILE, True)
    

    @java_hints(read="bool")
    def _constructor1(self, read):
        super(HistoryDbInitInfo, self).__init__(HistoryDbInitInfo.INITFILE, read)


