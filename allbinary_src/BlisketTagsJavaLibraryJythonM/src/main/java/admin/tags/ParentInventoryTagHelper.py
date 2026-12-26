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
# package admin.tags

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ParentInventoryTagHelper(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return ParentInventoryTagHelper.instance
    

    # throws Exception
    @java_hints(tagClass="object", parentTag="Tag")
    def isValid(self, tagClass, parentTag):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.tags.HelperTag import HelperTag
        if parentTag is None:
            raise Exception("Must have parent tag.")
        elif not (isinstance(parentTag, HelperTag)):
            stringBuffer = StringMaker()
            stringBuffer.append("Must have at least a ")
            stringBuffer.append("tags.HelperTag")
            stringBuffer.append(" as parent")
            stringBuffer.append("and not: ")
            stringBuffer.append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(parentTag)))
            raise Exception(unicode(stringBuffer))
# from javax.servlet.jsp.tagext.Tag import Tag
# from org.allbinary.logic.string.StringMaker import StringMaker
# from tags.HelperTag import HelperTag


def _ParentInventoryTagHelper_instance():
    return ParentInventoryTagHelper()

lazy_static(ParentInventoryTagHelper, "instance", _ParentInventoryTagHelper_instance)

