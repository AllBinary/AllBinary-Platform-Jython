# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.osgi.framework

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class Bundle(object):
    

    def getSymbolicName(self):
        raise NotImplementedError()
    

    # throws BundleException
    def start_j0(self):
        raise NotImplementedError()
    

    # throws BundleException
    @java_hints(options="int")
    def start_j1(self, options):
        raise NotImplementedError()

    def start(self, *args):
        implementation = Bundle.__dict__.get("start_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, Bundle)(*args)
        return super(Bundle, self).start(*args)


