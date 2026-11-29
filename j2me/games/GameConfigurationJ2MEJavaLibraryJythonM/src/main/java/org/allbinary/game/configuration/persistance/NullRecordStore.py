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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.javax.microedition.rms.RecordStore import RecordStore


@java_inherited_overloads
class NullRecordStore(RecordStore):
    NULL_RECORD_STORE = None

    def __init__(self):
        super(NullRecordStore, self).__init__()


def _NullRecordStore_NULL_RECORD_STORE():
    return NullRecordStore()

lazy_static(NullRecordStore, "NULL_RECORD_STORE", _NullRecordStore_NULL_RECORD_STORE)

