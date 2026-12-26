# -*- coding: utf-8 -*-
# 
# To change this license header, choose License Headers in Project Properties. 
# To change this template file, choose Tools | Templates 
# and open the template in the editor.  
# Generated Code Do Not Modify
# package org.allbinary.logic.communication.sql

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.communication.sql.AbSqlBean import AbSqlBean


@java_inherited_overloads
class AbDatabaseManagement(AbSqlBean):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("sqlCommandLog", None)
        vars(self).setdefault("GRANT_ALL", None)
        vars(self).setdefault("DOT_STAR", None)
        vars(self).setdefault("TO", None)
        vars(self).setdefault("AT_LOCALHOST", None)
        vars(self).setdefault("IDENTIFIED_BY", None)
        vars(self).setdefault("WITH_GRANT_OPTION", None)
        vars(self).setdefault("FAILED", None)
        vars(self).setdefault("GET_HOST_NAME", None)
        vars(self).setdefault("METHOD_ADD_USER", None)
        vars(self).setdefault("METHOD_ADD_USERS", None)
        vars(self).setdefault("METHOD_ADD_DB", None)
        vars(self).setdefault("METHOD_ADD_DATABASES", None)
        vars(self).setdefault("METHOD_ADD_TABLES", None)
        vars(self).setdefault("UNABLE_TO_CREATE_USER", None)
        vars(self).setdefault("UNABLE_TO_CREATE_DATABASE", None)
        vars(self).setdefault("UNABLE_TO_CREATE_TABLES", None)
        vars(self).setdefault("ADD_TABLES_RESULTS_LABEL", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.sqlCommandLog = StringMaker()
        self.GRANT_ALL = "GRANT SELECT, INSERT, UPDATE, DELETE, CREATE, DROP, INDEX, ALTER ON "
        self.DOT_STAR = ".*"
        self.TO = " TO "
        self.AT_LOCALHOST = "@localhost"
        self.IDENTIFIED_BY = " IDENTIFIED BY '"
        self.WITH_GRANT_OPTION = "' WITH GRANT OPTION"
        self.FAILED = "Failed"
        self.GET_HOST_NAME = "getHostName()"
        self.METHOD_ADD_USER = "addUser()"
        self.METHOD_ADD_USERS = "addUsers()"
        self.METHOD_ADD_DB = "addDb()"
        self.METHOD_ADD_DATABASES = "addDatabases()"
        self.METHOD_ADD_TABLES = "addTables()"
        self.UNABLE_TO_CREATE_USER = "Unable to Create User: "
        self.UNABLE_TO_CREATE_DATABASE = "Unable to Create Database: "
        self.UNABLE_TO_CREATE_TABLES = "Unable to Create Tables"
        self.ADD_TABLES_RESULTS_LABEL = "Add Table Results: "

    def __init__(self, *args):
        if len(args) == 1:
            AbDatabaseManagement.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "DatabaseConnectionInfoInterface" for base in type(args[0]).__mro__)):
            AbDatabaseManagement._constructor1_1(self, *args)
        else:
            AbDatabaseManagement._constructor1_2(self, *args)
    

    @java_hints(databaseConnectionInfoInterface="DatabaseConnectionInfoInterface")
    def _constructor1_1(self, databaseConnectionInfoInterface):
        AbDatabaseManagement._java_defaults(self)
        from ab.org.allbinary.business.init.db.DatabaseConnectionInfoInterface import DatabaseConnectionInfoInterface
        from ab.org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo
        super(AbDatabaseManagement, self).__init__(databaseConnectionInfoInterface)
        AbDatabaseManagement._init_fields(self)
    

    @java_hints(connectionInfo="DbConnectionInfo")
    def _constructor1_2(self, connectionInfo):
        AbDatabaseManagement._java_defaults(self)
        from ab.org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo
        super(AbDatabaseManagement, self).__init__(connectionInfo)
        AbDatabaseManagement._init_fields(self)
    

    def getHostName(self):
        try:
            addr = InetAddress.getLocalHost()
            return addr.getHostName()
        except Exception as e:
            self.logUtil.put(self.FAILED, self, self.GET_HOST_NAME, e)
            return None
    

    # throws Exception
    @java_hints(hostName="str", db="str", userName="str", password="str")
    def addDbUser_j4(self, hostName, db, userName, password):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(self.GRANT_ALL)
        stringBuffer.append(db)
        stringBuffer.append(self.DOT_STAR)
        stringBuffer.append(self.TO)
        stringBuffer.append(userName)
        stringBuffer.append(hostName)
        stringBuffer.append(self.IDENTIFIED_BY)
        stringBuffer.append(password)
        stringBuffer.append(self.WITH_GRANT_OPTION)
        sqlStatement = unicode(stringBuffer)
        self.sqlCommandLog.append(sqlStatement)
        self.sqlCommandLog.append(self.commonSeps.NEW_LINE)
        java_super_call(super(AbDatabaseManagement, self), "executeSQLStatement", sqlStatement)
        return True
    

    @java_hints(db="str", userName="str", password="str")
    def addDbUser_j3(self, db, userName, password):
        try:
            self.addDbUser(self.AT_LOCALHOST, db, userName, password)
            hostName = self.getHostName()
            if hostName is not None:
                self.addDbUser(hostName, db, userName, password)
            return True
        except Exception as e:
            self.logUtil.put((self.UNABLE_TO_CREATE_USER if self.UNABLE_TO_CREATE_USER is not None else "null") + (userName if userName is not None else "null"), self, self.METHOD_ADD_USER, e)
            return False

    def addDbUser(self, *args):
        implementation = AbDatabaseManagement.__dict__.get("addDbUser_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbDatabaseManagement)(*args)
        return super(AbDatabaseManagement, self).addDbUser(*args)
    

    @java_hints(db="str")
    def addDb(self, db):
        try:
            sqlStatement = (self.sqlStrings.CREATE_DATABASE if self.sqlStrings.CREATE_DATABASE is not None else "null") + (db if db is not None else "null")
            self.sqlCommandLog.append(sqlStatement)
            self.sqlCommandLog.append(self.commonSeps.NEW_LINE)
            java_super_call(super(AbDatabaseManagement, self), "executeSQLStatement", sqlStatement)
            return True
        except Exception as e:
            self.logUtil.put((self.UNABLE_TO_CREATE_DATABASE if self.UNABLE_TO_CREATE_DATABASE is not None else "null") + (db if db is not None else "null"), self, self.METHOD_ADD_DB, e)
            return False
# from java.net.InetAddress import InetAddress
# from org.allbinary.business.init.db.DatabaseConnectionInfoInterface import DatabaseConnectionInfoInterface
# from org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonStrings import CommonStrings


