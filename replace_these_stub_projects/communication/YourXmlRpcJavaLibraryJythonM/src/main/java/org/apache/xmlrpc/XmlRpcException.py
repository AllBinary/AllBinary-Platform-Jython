# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.apache.xmlrpc

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


@java_inherited_overloads
class XmlRpcException(Exception):
    

    @java_hints(code="int", message="str")
    def __init__(self, code, message):
        super(XmlRpcException, self).__init__(message)


