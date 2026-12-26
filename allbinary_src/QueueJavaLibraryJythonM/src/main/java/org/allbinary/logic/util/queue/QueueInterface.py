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
# package org.allbinary.logic.util.queue

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class QueueInterface(object):
    

    # throws Exception
    @java_hints(anyType="object")
    def offer(self, anyType):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(anyType="object")
    def remove_j1(self, anyType):
        raise NotImplementedError()
    

    # throws Exception
    def remove_j0(self):
        raise NotImplementedError()

    def remove(self, *args):
        implementation = QueueInterface.__dict__.get("remove_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, QueueInterface)(*args)
        return super(QueueInterface, self).remove(*args)


