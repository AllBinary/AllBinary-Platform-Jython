# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.osgi.framework

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
@java_inherited_overloads
class ServiceReference(object):
    

    @java_hints(key="str")
    def getProperty(self, key):
        raise NotImplementedError()
    

    def getPropertyKeys(self):
        raise NotImplementedError()


