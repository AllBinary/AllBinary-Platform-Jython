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
# package org.allbinary.logic.java.help

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class JavaHelpSetNotifier(object):
    vector = None
    

    def __init__(self):
        pass
    

    @staticmethod
    def get():
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return JavaHelpSetNotifier.vector
    

    @staticmethod
    @java_hints(helpSet="HelpSet")
    def isNotified(helpSet):
        from ab.java.net.URL import URL
        isNotified = False
        url = helpSet.getHelpSetURL()
        size = JavaHelpSetNotifier.vector.size()
        urlArray = JavaHelpSetNotifier.vector.toArray()
        for i in range(0, size):
            nextURL = urlArray[i]
            if java_compare_to(unicode(url), unicode(nextURL)) == 0:
                isNotified = True
        JavaHelpSetNotifier.vector.add(url)
        return isNotified
# from java.net.URL import URL
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.help.HelpSet import HelpSet


def _JavaHelpSetNotifier_vector():
    from ab.org.allbinary.util.BasicArrayList import BasicArrayList
    from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
    return BasicArrayListD()

lazy_static(JavaHelpSetNotifier, "vector", _JavaHelpSetNotifier_vector)

