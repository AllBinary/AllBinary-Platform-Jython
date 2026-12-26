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
# package org.allbinary.business.time

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class Time(object):

    def _init_fields(self):
        if "timeLong" not in vars(self): self.timeLong = None

    def __init__(self, *args):
        if len(args) == 1:
            Time.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or isinstance(args[0], basestring)):
            Time._constructor1_1(self, *args)
        else:
            Time._constructor1_2(self, *args)
    

    @java_hints(time="str")
    def _constructor1_1(self, time):
        Time._init_fields(self)
        self.timeLong = int(time)
    

    @java_hints(time="long")
    def _constructor1_2(self, time):
        Time._init_fields(self)
        self.timeLong = int(time)
    

    def getLong(self):
        return self.timeLong
    

    def getlong(self):
        return int(self.timeLong)
    

    def toString(self):
        return unicode(self.getLong())

    def __str__(self):
        return self.toString()


