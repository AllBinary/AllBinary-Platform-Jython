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
# package org.allbinary.game.configuration.persistance

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.javax.microedition.rms.RecordComparator import RecordComparator


class NullRecordComparator(RecordComparator):
    NULL_RECORD_COMPARATOR = None
    

    @java_hints(rec1="list[int]", rec2="list[int]")
    def compare(self, rec1, rec2):
        return 0


def _NullRecordComparator_NULL_RECORD_COMPARATOR():
    return NullRecordComparator()

lazy_static(NullRecordComparator, "NULL_RECORD_COMPARATOR", _NullRecordComparator_NULL_RECORD_COMPARATOR)

