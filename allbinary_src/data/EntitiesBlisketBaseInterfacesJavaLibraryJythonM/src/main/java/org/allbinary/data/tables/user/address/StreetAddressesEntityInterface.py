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
# package org.allbinary.data.tables.user.address

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.data.tables.BasicDataTableInterface import BasicDataTableInterface


# Java interface
@java_inherited_overloads
class StreetAddressesEntityInterface(BasicDataTableInterface):
    

    @java_hints(index="int")
    def remove(self, index):
        raise NotImplementedError()
    

    @java_hints(address="StreetAddress")
    def add(self, address):
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        raise NotImplementedError()
    

    @java_hints(address="StreetAddress")
    def update(self, address):
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        raise NotImplementedError()
    

    def getLastId(self):
        raise NotImplementedError()
    

    def getDefault(self):
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setDefault(self, value):
        raise NotImplementedError()
# from org.allbinary.business.user.address.StreetAddress import StreetAddress


