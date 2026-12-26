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
# package org.allbinary.business.installer

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class InitializerData(object):
    instance = None

    def _init_fields(self):
        self.DBUSER = "DBUSER"
        self.DBPASSWORD = "DBPASSWORD"
        self.ADMINJDBCDRIVER = "ADMIN_JDBCDRIVER"
        self.ADMINSCHEMA = "ADMINSCHEMA"
        self.ADMINSERVER = "ADMINSERVER"
        self.ADMINPORT = "ADMINPORT"
        self.CUSTOMERJDBCDRIVER = "CUSTOMER_JDBCDRIVER"
        self.CUSTOMERNAME = "CUSTOMERNAME"
        self.CUSTOMERUSERNAME = "CUSTOMERUSERNAME"
        self.CUSTOMERPASSWORD = "CUSTOMERPASSWORD"
        self.CUSTOMERSCHEMA = "CUSTOMERSCHEMA"
        self.CUSTOMERSERVER = "CUSTOMERSERVER"
        self.CUSTOMERPORT = "CUSTOMERPORT"
        self.HISTORYJDBCDRIVER = "HISTORY_JDBCDRIVER"
        self.HISTORYNAME = "HISTORYNAME"
        self.HISTORYUSERNAME = "HISTORYUSERNAME"
        self.HISTORYPASSWORD = "HISTORYPASSWORD"
        self.HISTORYSCHEMA = "HISTORYSCHEMA"
        self.HISTORYSERVER = "HISTORYSERVER"
        self.HISTORYPORT = "HISTORYPORT"
        self.LOGJDBCDRIVER = "LOG_JDBCDRIVER"
        self.LOGNAME = "LOGNAME"
        self.LOGUSERNAME = "LOGUSERNAME"
        self.LOGPASSWORD = "LOGPASSWORD"
        self.LOGSCHEMA = "LOGSCHEMA"
        self.LOGSERVER = "LOGSERVER"
        self.LOGPORT = "LOGPORT"
        self.INVENTORYJDBCDRIVER = "INVENTORY_JDBCDRIVER"
        self.INVENTORYNAME = "INVENTORYNAME"
        self.INVENTORYUSERNAME = "INVENTORYUSERNAME"
        self.INVENTORYPASSWORD = "INVENTORYPASSWORD"
        self.INVENTORYSCHEMA = "INVENTORYSCHEMA"
        self.INVENTORYSERVER = "INVENTORYSERVER"
        self.INVENTORYPORT = "INVENTORYPORT"
        self.STATICPAGESJDBCDRIVER = "STATICPAGES_JDBCDRIVER"
        self.STATICPAGESNAME = "STATICPAGESNAME"
        self.STATICPAGESUSERNAME = "STATICPAGESUSERNAME"
        self.STATICPAGESPASSWORD = "STATICPAGESPASSWORD"
        self.STATICPAGESSCHEMA = "STATICPAGESSCHEMA"
        self.STATICPAGESSERVER = "STATICPAGESSERVER"
        self.STATICPAGESPORT = "STATICPAGESPORT"

    def __init__(self):
        InitializerData._init_fields(self)
    

    @staticmethod
    def getInstance():
        return InitializerData.instance
    

    def getJdbcDriverSolutionInfo(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append("The following describes the possible problems and solutions regarding the Jdbc Driver error(s):<p/>")
        stringBuffer.append("1. A JDBC driver you specified is not in your classpath.<br/>")
        stringBuffer.append("Solution 1: Move the JDBC driver into any directory specified in the existing classpath. <br/>")
        stringBuffer.append("Solution 2: Add the directory that contains the JDBC driver to the classpath.<br/>")
        stringBuffer.append("Solution 3: Add the JDBC driver to the WEB-INF/lib directory where you installed this webapp.<br/>")
        stringBuffer.append("2. The JDBC driver you specified does not exit.<br/>")
        stringBuffer.append("Solution: Get a JDBC driver. <br/>")
        stringBuffer.append("3. The JDBC driver you specified is not valid.<br/>")
        stringBuffer.append("Solution: Use a valid JDBC driver.<p/>")
        return unicode(stringBuffer)
# from org.allbinary.logic.string.StringMaker import StringMaker


def _InitializerData_instance():
    return InitializerData()

lazy_static(InitializerData, "instance", _InitializerData_instance)

