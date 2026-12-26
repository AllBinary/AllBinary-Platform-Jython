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
# package org.allbinary.media.image.filter

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_equals
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
# from javax.swing.filechooser.FileFilter import FileFilter


#TWB - replace with file visitor version
@java_inherited_overloads
class ImageFileFilter(FileFilter):

    def __init__(self):
        super(ImageFileFilter, self).__init__()
    

    @java_hints(f="File")
    def accept(self, f):
        from ab.java.io.File import File
        if java_predicate(f, "isDirectory"):
            return True
        s = f.getName()
        i = s.rfind('.')
        if i > 0 and i < (_jw if [_jw for _jw in (len(s) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            ext = java_substring(s, (_jw if [_jw for _jw in (i + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)).lower()
            if java_equals(ext, "jpg") or java_equals(ext, "jpeg"):
                return True
        return False
    

    def getDescription(self):
        return "Accepts .jpg and .jpeg files"
# from java.io.File import File


