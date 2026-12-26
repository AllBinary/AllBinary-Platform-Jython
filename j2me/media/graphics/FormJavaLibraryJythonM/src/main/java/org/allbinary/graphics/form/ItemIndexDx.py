# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.graphics.form

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ItemIndexDx(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return ItemIndexDx.instance
    

    # throws Exception
    @java_hints(index="int", item="ABCustomItem", dx="int", dy="int")
    def getDx(self, index, item, dx, dy):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return 0
# from org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem


def _ItemIndexDx_instance():
    return ItemIndexDx()

lazy_static(ItemIndexDx, "instance", _ItemIndexDx_instance)

